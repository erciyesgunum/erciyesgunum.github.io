import re,json,html,sys,time,datetime,urllib.request
U="https://www.kayserierciyes.com.tr/pist-ve-teleferik-bilgisi"
def duz(h):
    h=re.sub(r"(?is)<(script|style).*?</\1>|<!--.*?-->"," ",h)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",h)))
def coz(h):
    t=duz(h); p={}
    for m in re.finditer(r"\bNo\s*(\d{1,2}[a-c]?)(?:\s*\([^)]*\))?\s*-?\s*(Açık|Kapalı)",t):
        v=int(m[2]=="Açık")
        if p.get(m[1],v)!=v: sys.exit("ayni pist iki farkli durumda: "+m[1])
        p[m[1]]=v
    return p
def diger(h):
    # kapi basligindan sonra gelen yuruyen bant ve kizak alani satirlari
    k=None; d={}
    for m in re.finditer(r"\b(Develi|Tekir|Hisarc[ıi]k|Hac[ıi]lar) Kap[ıi]\b|\b(?:(Y[üu]r[üu]yen Bant)\s*(\d?)|(K[ıi]zak Alan[ıi]))\s*-?\s*(Açık|Kapalı)",duz(h)):
        if m[1]: k=m[1].replace("cik","cık").replace("Haci","Hacı"); continue
        if k: d.setdefault(k,{})["Yürüyen bant"+(" "+m[3] if m[3] else "") if m[2] else "Kızak alanı"]=int(m[5]=="Açık")
    return d
if __name__=="__main__":
    q=urllib.request.Request(U,headers={"User-Agent":"Mozilla/5.0 (compatible; erciyesgunum)"})
    for i in range(5):
        try: h=urllib.request.urlopen(q,timeout=25).read().decode("utf-8","replace"); break
        except OSError as e: print(i+1,"deneme:",e); time.sleep(30 if i<4 else 0)
    else: sys.exit("resmi siteye ulasilamadi")
    p=coz(h)
    print(len(p),"pist,",sum(p.values()),"acik"); d=diger(h); print(d)
    if len(p)<30: sys.exit("pistler okunamadi")
    z=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    json.dump({"zaman":z,"pist":p,"diger":d},open("durum.json","w"),separators=(",",":"))
