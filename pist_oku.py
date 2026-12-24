import re,json,html,sys,time,datetime,urllib.request
U="https://www.kayserierciyes.com.tr/pist-ve-teleferik-bilgisi"
def coz(h):
    h=re.sub(r"(?is)<(script|style).*?</\1>|<!--.*?-->"," ",h)
    t=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",h)))
    p={}
    for m in re.finditer(r"\bNo\s*(\d{1,2}[a-c]?)(?:\s*\([^)]*\))?\s*-?\s*(Açık|Kapalı)",t):
        v=int(m[2]=="Açık")
        if p.get(m[1],v)!=v: sys.exit("ayni pist iki farkli durumda: "+m[1])
        p[m[1]]=v
    return p
if __name__=="__main__":
    q=urllib.request.Request(U,headers={"User-Agent":"Mozilla/5.0 (compatible; erciyesgunum)"})
    for i in range(5):
        try: h=urllib.request.urlopen(q,timeout=25).read().decode("utf-8","replace"); break
        except OSError as e: print(i+1,"deneme:",e); time.sleep(30 if i<4 else 0)
    else: sys.exit("resmi siteye ulasilamadi")
    p=coz(h)
    print(len(p),"pist,",sum(p.values()),"acik")
    if len(p)<30: sys.exit("pistler okunamadi")
    z=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    json.dump({"zaman":z,"pist":p},open("durum.json","w"),separators=(",",":"))
