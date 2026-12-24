# usage: python3 publish.py <day> <YYYY-MM-DD> [HH:MM x6 TR times]
import sys,json,os,datetime,yt,meta
D=os.path.dirname(os.path.abspath(__file__)); U=D+"/uploads.json"
up=json.load(open(U)) if os.path.exists(U) else {}
CH="UCqgED6fX9MZE0M1SNhinWZg"  # Şirket Mezarlığı
_s,_h,_b=yt.api("GET","https://youtube.googleapis.com/youtube/v3/channels?part=id&mine=true")
_me=[i["id"] for i in json.loads(_b).get("items",[])] if _s==200 else []
if CH not in _me: print("FAIL wrong_channel token kanalı:",_me,"beklenen:",CH); sys.exit(2)
day=int(sys.argv[1]); date=sys.argv[2]
times=sys.argv[3:] or ["08:30","12:30","16:00","19:00","21:00","23:00"]
for m,tm in zip(meta.day(day),times):
    key=os.path.basename(m["file"])[:-4]
    t=datetime.datetime.fromisoformat(f"{date}T{tm}:00+03:00").astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    sn={"title":m["title"],"description":m["desc"],"tags":m["tags"],"categoryId":"27","defaultLanguage":"tr","defaultAudioLanguage":"tr"}
    st={"privacyStatus":"private","publishAt":t,"selfDeclaredMadeForKids":False,"embeddable":True,"publicStatsViewable":True}
    if key in up and os.environ.get("ONLY_NEW"): continue
    if key in up:
        s,h,b=yt.api("PUT","https://youtube.googleapis.com/youtube/v3/videos?part=snippet,status",{"id":up[key],"snippet":sn,"status":st})
        if s!=200: print("FAIL update",key,s,b[:300]); continue
        vid=up[key]
    else:
        try: r=yt.upload(m["file"],{"snippet":sn,"status":st})
        except Exception as e: print("FAIL upload",key,str(e)[:300]); break
        vid=r["id"]; up[key]=vid; json.dump(up,open(U,"w"),indent=1)
    if m["thumb"]:
        s,h,b=yt.api("POST",f"https://youtube.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",open(m["thumb"],"rb").read(),"image/png")
        print("thumb",s,b[:200] if s!=200 else "")
    print("OK",key,vid,tm,flush=True)
