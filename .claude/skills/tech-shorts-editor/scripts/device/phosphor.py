# python3 -I phosphor.py PAGE.html name name:fill .. : adds more line icons (Phosphor, MIT) to the list I={..} of iphone_duo.html
import io,json,re,sys,tarfile,urllib.request
f=sys.argv[1];t=open(f).read();m=re.search(r'const I=(\{.*?\});const sv',t,re.S);I=json.loads(m[1])
z=tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen('https://registry.npmjs.org/@phosphor-icons/core/-/core-2.1.1.tgz',timeout=90).read()))
for a in sys.argv[2:]:
    n,_,k=a.partition(':');s=z.extractfile(f"package/assets/{'fill' if k else 'regular'}/{n}{'-fill' if k else ''}.svg").read().decode();I[n]=''.join(re.findall(r'<(?:path|circle|rect)[^>]*/>',s))
open(f,'w').write(t[:m.start(1)]+json.dumps(I)+t[m.end(1):]);print(len(I),'icons')
