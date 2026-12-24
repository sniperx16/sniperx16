import json,urllib.request,urllib.parse,time,os
D=os.path.dirname(os.path.abspath(__file__))
def token():
    t=json.load(open(D+"/token.json"));c=json.load(open(D+"/client.json"))
    if t.get("exp",0)<time.time()+60:
        r=json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token",data=urllib.parse.urlencode({"client_id":c["id"],"client_secret":c["secret"],"refresh_token":t["refresh_token"],"grant_type":"refresh_token"}).encode())))
        t["access_token"]=r["access_token"];t["exp"]=time.time()+r["expires_in"];json.dump(t,open(D+"/token.json","w"))
    return t["access_token"]
def api(method,url,body=None,ctype="application/json",headers={}):
    h={"Authorization":"Bearer "+token(),**headers}
    data=None
    if body is not None:
        data=body if isinstance(body,bytes) else json.dumps(body).encode(); h["Content-Type"]=ctype
    r=urllib.request.Request(url,data=data,method=method,headers=h)
    try:
        resp=urllib.request.urlopen(r); return resp.status,dict(resp.headers),resp.read()
    except urllib.error.HTTPError as e: return e.code,dict(e.headers),e.read()
def upload(path,meta):
    import os
    size=os.path.getsize(path)
    s,h,b=api("POST","https://youtube.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",meta,"application/json; charset=UTF-8",{"X-Upload-Content-Type":"video/mp4","X-Upload-Content-Length":str(size)})
    if s!=200: raise Exception(f"init {s} {b[:500]}")
    loc=h.get("Location") or h.get("location")
    data=open(path,"rb").read()
    for attempt in range(5):
        s,h,b=api("PUT",loc,data,"video/mp4")
        if s in (200,201): return json.loads(b)
        time.sleep(5*(attempt+1))
    raise Exception(f"upload {s} {b[:500]}")
