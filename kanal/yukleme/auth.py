# usage: python3 auth.py start  -> prints code;  python3 auth.py poll -> saves token.json
import json,sys,time,urllib.request,urllib.parse,os
import os
D=os.path.dirname(os.path.abspath(__file__))
C=json.load(open(D+"/client.json"))
def post(u,d):
    r=urllib.request.Request(u,data=urllib.parse.urlencode(d).encode())
    try: return json.load(urllib.request.urlopen(r))
    except urllib.error.HTTPError as e: return json.load(e)
if sys.argv[1]=="start":
    r=post("https://oauth2.googleapis.com/device/code",{"client_id":C["id"],"scope":"https://youtube.googleapis.com/auth/youtube"})
    json.dump(r,open(D+"/device.json","w")); print(r.get("user_code"),r.get("verification_url"),r.get("error"),r.get("error_description"))
else:
    d=json.load(open(D+"/device.json"))
    for _ in range(180):
        r=post("https://oauth2.googleapis.com/token",{"client_id":C["id"],"client_secret":C["secret"],"device_code":d["device_code"],"grant_type":"urn:ietf:params:oauth:grant-type:device_code"})
        if "refresh_token" in r:
            json.dump(r,open(D+"/token.json","w")); os.chmod(D+"/token.json",0o600); print("OK"); break
        if r.get("error") not in ("authorization_pending","slow_down"): print(r); break
        time.sleep(d.get("interval",5))
