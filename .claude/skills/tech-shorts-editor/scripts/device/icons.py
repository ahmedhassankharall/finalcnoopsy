# python3 -I icons.py FOLDER name name .. : current app icons from the App Store (256 px) -> FOLDER/name.png. Never put them into the project.
import json,os,sys,urllib.request
A=dict(facetime=1110145091,calendar=1108185179,photos=1584215428,camera=1584216193,mail=1108187098,notes=1110145109,reminders=1108187841,clock=1584215688,maps=915056765,weather=1069513131,files=1232058109,wallet=1160481993,books=364709193,phone=1146562108,safari=1146562112,messages=1146560473,music=1108187390,podcasts=525463029,health=1242545199,home=1110145103,shortcuts=1462947752,findmy=1514844621,stocks=1069512882,calculator=1069511488,voicememos=1069512134,contacts=1069512615,compass=1067456176,translate=1514844618,whatsapp=310633997,youtube=544007664,instagram=389801252,tiktok=835599320,facebook=284882215,snapchat=447188370,spotify=324684580,netflix=363590051,uber=368677368,gmaps=585027354,gmail=422689480,chrome=535886823,x=333903271,telegram=686449807,linkedin=288429040,pinterest=429047995,amazon=297606951,discord=985746746,zoom=546505307,canva=897446215,capcut=1500855883,duolingo=570060128,reddit=1064216828,shazam=284993459,messenger=454638411,gdrive=507874739,teams=1113153706,twitch=460177396,ebay=282614216,airbnb=401626263,booking=367003839,paypal=283646709,chatgpt=6448311069,claude=6473753684,candy=553834731,roblox=431946152,edge=1288723196,onedrive=477537958,outlook=951937596,word=586447913)
d=sys.argv[1]; N=sys.argv[2:] or list(A); os.makedirs(d,exist_ok=True)
r=json.load(urllib.request.urlopen('https://itunes.apple.com/lookup?country=us&entity=software&id='+','.join(str(A[n]) for n in N),timeout=40)); by={x['trackId']:x for x in r['results'] if 'artworkUrl512' in x}
for n in N:
    x=by.get(A[n])
    if not x: print(n,'MISSING'); continue
    open(f'{d}/{n}.png','wb').write(urllib.request.urlopen(x['artworkUrl512'].replace('512x512bb.jpg','256x256bb.png'),timeout=30).read())
print(len(N),'icons')
# the store picture of Music is black on white; the phone shows it red with a white note
if 'music' in N and os.path.exists(f'{d}/music.png'):
    sys.path=[p for p in sys.path if p]
    from PIL import Image
    im=Image.open(f'{d}/music.png').convert('RGBA');g=im.convert('L');w,h=im.size;o=Image.new('RGBA',(w,h))
    if g.getpixel((w//2,h//12))>200:
        for y in range(h):
            c=(255-5*y/h,95-60*y/h,115-55*y/h)
            for x in range(w):
                n=1-min(1,g.getpixel((x,y))/225);o.putpixel((x,y),tuple(int(v*(1-n)+255*n) for v in c)+(im.getpixel((x,y))[3],))
        o.save(f'{d}/music.png')
