import json,re
import os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+"/../../video")
IDS=["nokia","blockbuster","kodak","blackberry","yahoo","myspace","toysrus","theranos","ftx","enron","wirecard","madoff","wework","fyre","vine","googleplus","segway","quibi","pebble","atari","commodore","panam","polaroid","sears","concorde","saab","daewoo","lehman"]
V=json.load(open(H+"/seo.json"))
SPEC={}
for w in range(1,5):
    for s in json.load(open(f"{H}/specs/w{w}.json")): SPEC[s["id"]]=s
import os.path
TT=json.load(open(H+"/titles.json")) if os.path.exists(H+"/titles.json") else {}
SLOTS=["0830-biliyor-muydun","1230-sok-rakam","1600-kotu-karar","1900-uzun","2100-fragman","2300-tartisma"]
def clean(t): return re.sub(r"\{([^|}]*)\|[^}]*\}",r"\1",t).strip()
def day(d):  # d = 1..28
    i=d-1; n=IDS[i]; w=i//7+1; v=V[i]; name=v["n"]; out=[]
    tags=[t.strip() for t in v["tags"].split(",")]
    for sl in SLOTS:
        if sl=="1900-uzun":
            f=f"{R}/hafta-{w}/{n}-1900-uzun.mp4"
            chap=open(f"{R}/hafta-{w}/{n}{'-1900-uzun' if w==1 else ''}-bolumler.txt").read().split("\n",1)[1].strip()
            desc=re.sub(r"BÖLÜMLER\n.*?\n\n","BÖLÜMLER\n"+chap+"\n\n",v["desc"],flags=re.S)
            thumb=f"{R}/hafta-{w}/{n}{'-1900-uzun' if w==1 else ''}-kucukresim.png"
            out.append(dict(slot=sl,file=f,title=v["t"][:100],desc=desc,tags=tags,thumb=thumb,pin=v["pin"]))
        else:
            sid=f"{n}-{sl}"; b=[clean(x[0]) for x in SPEC[sid]["beats"] if clean(x[0])]
            hook=b[0]
            if len(hook)<30 and len(b)>1: hook+=" "+b[1]
            suf="" if name.split()[0].lower() in hook.lower() else " | "+name
            lim=91-len(suf)
            if len(hook)>lim: hook=hook[:lim-1].rsplit(" ",1)[0].rstrip(",.:;")+"…"
            hook=(hook.rstrip(".") if suf else hook)+suf
            title=f"{hook} #shorts"
            if sid in TT: title=TT[sid]+" #shorts"
            body=" ".join(b[:3])
            extra={"2300-tartisma":"Sen olsan ne yapardın? Yorumlara yaz.","2100-fragman":f"{name} hikâyesinin tamamı kanalda.","1600-kotu-karar":f"{name} hikâyesinin tamamı her akşam 19:00'da Şirket Mezarlığı'nda."}.get(sl,"Tam hikâye her akşam 19:00'da Şirket Mezarlığı'nda.")
            tagname=re.sub(r"[^\wçğıöşüÇĞİÖŞÜ]","",name)
            desc=f"{body}\n\n{extra}\n\nMezarlıkta her gün yeni bir taş var. Abone ol, zili aç.\n\n#ŞirketMezarlığı #{tagname} #shorts"
            out.append(dict(slot=sl,file=f"{R}/hafta-{w}/{sid}.mp4",title=title,desc=desc,tags=tags[:10]+["shorts"],thumb=None))
    return out
if __name__=="__main__":
    import sys
    for m in day(int(sys.argv[1])): print(m["slot"],"|",m["title"],"|",len(m["title"]),"\n",m["desc"][:400],"\n")
