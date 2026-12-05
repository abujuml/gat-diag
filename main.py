
import asyncio, os, requests, urllib.parse, json
from apify import Actor
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
H={"content-type":"application/x-www-form-urlencoded;charset=UTF-8","user-agent":UA,"origin":"https://adstransparency.google.com","referer":"https://adstransparency.google.com/"}
URL="https://adstransparency.google.com/anji/_/rpc/SearchService/SearchCreatives?authuser=0"
BODY="f.req="+urllib.parse.quote(json.dumps({"2":40,"3":{"12":{"1":"nike.com","2":True},"8":[2826]},"7":{"1":1}},separators=(",",":")))
async def main():
    async with Actor:
        for label,proxies in (("DIRECT",None),("PROXY",{"http":os.environ["APIFY_PROXY_PASSWORD"] and f"http://auto:{os.environ['APIFY_PROXY_PASSWORD']}@proxy.apify.com:8000","https":f"http://auto:{os.environ['APIFY_PROXY_PASSWORD']}@proxy.apify.com:8000"})):
            try:
                r=requests.post(URL,data=BODY,headers=H,timeout=25,proxies=proxies,allow_redirects=False)
                Actor.log.info(f"=== {label}: HTTP {r.status_code} | len={len(r.text)} | location={r.headers.get('location','-')[:80]}")
                Actor.log.info(f"=== {label} headers: " + json.dumps({k:v for k,v in r.headers.items() if k.lower() in ('retry-after','x-rate-limit-limit','x-rate-limit-remaining','x-ratelimit-reset','server','content-type','x-content-type-options','via','x-goog-quota-remaining','x-goog-quota-reason')}) )
                Actor.log.info(f"=== {label} body[:1200]: " + r.text[:1200].replace("\n"," "))
            except Exception as e:
                Actor.log.warning(f"=== {label} EXC {type(e).__name__}: {str(e)[:200]}")
asyncio.run(main())
