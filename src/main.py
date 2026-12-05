import asyncio, os, requests, urllib.parse, json
from apify import Actor
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
H={"content-type":"application/x-www-form-urlencoded;charset=UTF-8","user-agent":UA,"origin":"https://adstransparency.google.com","referer":"https://adstransparency.google.com/"}
URL="https://adstransparency.google.com/anji/_/rpc/SearchService/SearchCreatives?authuser=0"
BODY="f.req="+urllib.parse.quote(json.dumps({"2":40,"3":{"12":{"1":"nike.com","2":True},"8":[2826]},"7":{"1":1}},separators=(",",":")))
SUGG="https://adstransparency.google.com/anji/_/rpc/SearchService/SearchSuggestions?authuser=0"
SBODY="f.req="+urllib.parse.quote(json.dumps({"1":"nike.com","2":3,"3":3},separators=(",",":")))
async def main():
    async with Actor:
        pw=os.environ.get("APIFY_PROXY_PASSWORD","")
        px={"http":f"http://auto:{pw}@proxy.apify.com:8000","https":f"http://auto:{pw}@proxy.apify.com:8000"}
        out=[]
        for label,proxies in (("DIRECT",None),("PROXY",px)):
            for name,url,body in (("Suggestions",SUGG,SBODY),("Creatives",URL,BODY)):
                try:
                    r=requests.post(url,data=body,headers=H,timeout=25,proxies=proxies,allow_redirects=False)
                    out.append({"path":label+" "+name,"status":r.status_code,"len":len(r.text),"location":r.headers.get("location","")[:90],
                        "hdr":{k:v for k,v in r.headers.items() if k.lower() in ("retry-after","server","content-type","x-rate-limit-limit","x-ratelimit-remaining")},"body":r.text[:600]})
                except Exception as e:
                    out.append({"path":label+" "+name,"error":f"{type(e).__name__}: {str(e)[:200]}"})
        await Actor.push_data(out)
        print("DONE", json.dumps(out)[:300])
asyncio.run(main())
