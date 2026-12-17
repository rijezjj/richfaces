
import asyncio, json, re, time, os, hashlib
from camoufox.async_api import AsyncCamoufox

URL = "https://apkpure.com/hermes-agent-on-android/ai.nousresearch.hermes.mobile"
LOGF = open("out/log.txt","a") if os.path.isdir("out") else None

def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    if LOGF:
        LOGF.write(s+"\n"); LOGF.flush()

async def main():
    res = {}
    async with AsyncCamoufox(headless=False, humanize=True, geoip=True) as browser:
        page = await browser.new_page()
        await page.goto(URL, wait_until="domcontentloaded", timeout=120000)
        title = ""
        for i in range(90):
            await asyncio.sleep(2)
            title = await page.title()
            if "just a moment" not in title.lower():
                break
            if i % 10 == 0:
                try:
                    log("t=%ds title=%s" % (i*2, title), (await page.inner_text("body"))[:200].replace("\n"," "))
                except Exception as e:
                    log("inner_text err", str(e)[:80])
        log("title final:", title)
        res["title"] = title
        html = await page.content()
        res["len"] = len(html)
        res["pkg"] = "ai.nousresearch.hermes.mobile" in html
        links = sorted(set(re.findall(r'href="([^"]+)"', html)))
        res["n_links"] = len(links)
        res["dl"] = [l for l in links if ("download" in l.lower() or ".apk" in l.lower() or "xapk" in l.lower() or "d.apkpure" in l)][:60]
        res["urls_sample"] = sorted(set(re.findall(r'https?://[^"\'\s<>]+', html)))[:120]
        open("out/page5.html","w").write(html)
        log(json.dumps({k:v for k,v in res.items() if k!="urls_sample"}, indent=1)[:4000])
        log("URLS_SAMPLE:", json.dumps(res["urls_sample"])[:3000])
        # attempt download from candidates
        cand = []
        for l in res["dl"]:
            if "/download" in l: cand.append(l)
        cand += [l for l in res["dl"] if "d.apkpure" in l]
        cand += [l for l in res["urls_sample"] if "d.apkpure" in l or l.endswith(".apk") or "xapk" in l.lower()]
        ctx = page.context
        for u in cand[:8]:
            try:
                r = await ctx.request.get(u, timeout=300000)
                body = await r.body()
                ct = r.headers.get("content-type","")
                log("GET", u, r.status, ct, len(body))
                if len(body) > 1000000:
                    open("out/hermes-mobile.apk","wb").write(body)
                    res["downloaded_from"] = u
                    res["size"] = len(body)
                    res["sha256"] = hashlib.sha256(body).hexdigest()
                    log("SAVED", res["size"], res["sha256"])
                    break
            except Exception as e:
                log("DL ERR", u, str(e)[:150])
        open("out/cf5.json","w").write(json.dumps(res, indent=1))
    log("done")

asyncio.run(main())
