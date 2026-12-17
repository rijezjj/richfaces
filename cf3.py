
import asyncio, json, re, time, os, hashlib
from camoufox.async_api import AsyncCamoufox

URL = "https://apkpure.com/hermes-agent-on-android/ai.nousresearch.hermes.mobile"

async def main():
    res = {}
    async with AsyncCamoufox(headless=False, humanize=True, geoip=True, os=["linux","macos","windows"]) as browser:
        page = await browser.new_page()
        await page.goto(URL, wait_until="domcontentloaded", timeout=120000)
        title = ""
        for i in range(30):
            await asyncio.sleep(2)
            title = await page.title()
            if "just a moment" not in title.lower():
                break
        res["title"] = title
        html = await page.content()
        res["len"] = len(html)
        res["pkg"] = "ai.nousresearch.hermes.mobile" in html
        links = sorted(set(re.findall(r'href="([^"]+)"', html)))
        res["dl"] = [l for l in links if ("download" in l.lower() or "apkpure" in l or l.lower().endswith(".apk") or "xapk" in l.lower() or "d.apkpure" in l)][:60]
        res["all_apk_mentions"] = sorted(set(re.findall(r'https?://[^"\'\s<>]+', html)))[:80]
        open("out/camoufox.html","w").write(html)
        try:
            await page.screenshot(path="out/camoufox.jpg", type="jpeg", quality=60)
        except Exception as e:
            res["shot_err"] = str(e)[:100]
        print(json.dumps({k:v for k,v in res.items() if k!="all_apk_mentions"}, indent=1)[:3000])
        # attempt download
        cand = [l for l in res["dl"] if "/download" in l]
        cand += [l for l in res["dl"] if "d.apkpure" in l]
        ctx = page.context
        for u in cand[:6]:
            try:
                r = await ctx.request.get(u, timeout=180000)
                body = await r.body()
                ct = r.headers.get("content-type","")
                print("GET", u, r.status, ct, len(body))
                if len(body) > 1000000:
                    open("out/hermes-mobile.apk","wb").write(body)
                    res["downloaded_from"] = u
                    res["size"] = len(body)
                    res["sha256"] = hashlib.sha256(body).hexdigest()
                    with open("out/hermes-mobile.apk","wb") as f: f.write(body)
                    print("SAVED", res["size"], res["sha256"])
                    break
            except Exception as e:
                print("DL ERR", u, str(e)[:150])
        open("out/cf3.json","w").write(json.dumps(res, indent=1))
    print("done")

asyncio.run(main())
