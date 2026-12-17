# Generates narrator lines with ElevenLabs, one file per line. Usage: tts2.py OUTDIR lines.json [ids...]
# The key comes from ELEVEN_KEY or tools/.eleven_key, which is git-ignored and never committed.
import json,os,sys,urllib.request,urllib.error
HERE=os.path.dirname(os.path.abspath(__file__))
K=os.environ.get('ELEVEN_KEY') or open(os.path.join(HERE,'.eleven_key')).read().strip();VOICE='uScy1bXtKz8vPzfdFsFw'
OUT=sys.argv[1];lines=json.load(open(sys.argv[2]));ids=sys.argv[3:] or list(lines)
for i in ids:
    body=json.dumps({"text":lines[i],"model_id":"eleven_v4","language_code":"it",
        "voice_settings":{"stability":0.5,"similarity_boost":0.75}}).encode()
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",data=body,
        headers={"xi-api-key":K,"Content-Type":"application/json","Accept":"audio/mpeg"})
    try:
        d=urllib.request.urlopen(req,timeout=120).read();open(os.path.join(OUT,i+'.mp3'),'wb').write(d);print(i,len(d),flush=True)
    except urllib.error.HTTPError as e:
        print(i,'ERR',e.code,e.read()[:300]);break
