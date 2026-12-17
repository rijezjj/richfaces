
mkdir -p out
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
: > out/probe.txt
while read -r u; do
  [ -z "$u" ] && continue
  code=$(curl -s -m 25 -o /tmp/o -w '%{http_code}' -A "$UA" -L "$u")
  sz=$(wc -c < /tmp/o)
  pkg=$(grep -c 'ai.nousresearch.hermes.mobile' /tmp/o || true)
  echo "$code $sz pkg=$pkg $u" >> out/probe.txt
done <<'EOF'
https://apkcombo.com/search/hermes%20agent
https://apkcombo.com/hermes-agent-on-android/ai.nousresearch.hermes.mobile/
https://apkfab.com/search?q=hermes+agent
https://apkfab.com/ai.nousresearch.hermes.mobile
https://apk.support/app/ai.nousresearch.hermes.mobile
https://apk.support/search?q=hermes
https://apkdl.in/app/ai.nousresearch.hermes.mobile
https://apkdl.in/search?q=hermes
https://apkmonk.com/app/ai.nousresearch.hermes.mobile/
https://apkmonk.com/search/hermes
https://apksos.com/app/ai.nousresearch.hermes.mobile
https://apksos.com/search?q=hermes
https://apkfollow.com/app/ai.nousresearch.hermes.mobile/
https://apkfollow.com/?s=hermes
https://apkgk.com/search?q=hermes
https://apkhere.com/app/ai.nousresearch.hermes.mobile
https://apkhere.com/?s=hermes
https://androidappsapk.co/?s=hermes
https://apkplz.net/search?q=hermes
https://appmirror.net/search?q=hermes
https://apkdir.com/search?q=hermes
https://apkwarrior.com/?s=hermes
https://apkmaza.com/?s=hermes
https://apkpremier.com/search?q=hermes
https://apknite.com/?s=hermes
https://apkheart.com/?s=hermes
https://apkcreed.com/?s=hermes
https://apkscloud.com/?s=hermes
https://apkgit.com/?s=hermes
https://apkshelf.com/?s=hermes
https://apkcort.com/?s=hermes
https://apkfun.com/search?q=hermes
https://apkswin.com/?s=hermes
https://apkpremium.com/?s=hermes
https://apkpure.net/hermes-agent-on-android/ai.nousresearch.hermes.mobile
https://apps.evozi.com/apk-downloader/?id=ai.nousresearch.hermes.mobile
https://apkcombo.app/hermes-agent-on-android/ai.nousresearch.hermes.mobile
https://apkpure.com/hermes-agent-on-android/ai.nousresearch.hermes.mobile
https://www.apkmirror.com/?post_type=app_release&searchtype=apk&s=hermes
EOF
cat out/probe.txt
git config user.email "418309356@qq.com"
git config user.name "gh-actions"
git add -A out
git commit -m "site probe" || true
git push origin HEAD:pw
