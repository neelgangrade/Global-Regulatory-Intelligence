import json,re,datetime,urllib.request,xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
FEEDS={"US FDA":["https://www.fda.gov/about-fda/contact-fda/stay-informed/rss-feeds/press-releases/rss.xml","https://www.fda.gov/about-fda/contact-fda/stay-informed/rss-feeds/drugs/rss.xml"],
"EMA":["https://www.ema.europa.eu/en/news.xml"],
"MHRA":["https://www.gov.uk/government/organisations/medicines-and-healthcare-products-regulatory-agency.atom"]}
RULES=[("Safety","recall|safety|alert|warning"),("Guidance","guidance|guideline|consultation"),("Approval","approv|authori[sz]"),("Quality","gmp|manufactur|quality"),("Clinical","clinical|trial")]
def day(s):
    try: return parsedate_to_datetime(s).date().isoformat()
    except Exception: return s[:10]
items={i["link"]:i for i in json.load(open("updates.json"))["items"]}
ok=0
for name,urls in FEEDS.items():
    for url in urls:
        try:
            root=ET.fromstring(urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0 RegIntelMonitor"}),timeout=30).read())
            n=0
            for e in root.iter():
                if e.tag.split("}")[-1] not in("item","entry"): continue
                f={c.tag.split("}")[-1]:(c.text or c.get("href") or "").strip() for c in e}
                title,link=f.get("title",""),f.get("link","")
                if not title or not link: continue
                summary=re.sub("<[^>]+>","",f.get("description") or f.get("summary",""))[:300]
                cat=next((c for c,p in RULES if re.search(p,title+" "+summary,re.I)),"Other")
                items[link]=dict(authority=name,title=title,link=link,summary=summary,category=cat,date=day(f.get("pubDate") or f.get("updated","")));n+=1
            ok+=n>0; print("OK",name,n,url)
        except Exception as x: print("FAILED",name,url,x)
if not ok: raise SystemExit("No feed returned data")
out=sorted(items.values(),key=lambda i:i["date"],reverse=True)[:600]
json.dump({"updated":datetime.date.today().isoformat(),"items":out},open("updates.json","w"),indent=1)
