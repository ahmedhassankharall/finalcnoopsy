# python3 -I duo_photos.py FOLDER : wallpaper, photo widget and gallery of the iPhone Duo (free landscape photos of Lorem Picsum / Unsplash, no people) -> FOLDER/ph. Never put them into the project.
import os,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
d=sys.argv[1]+'/ph/';os.makedirs(d,exist_ok=True)
L=[(f'{i}.jpg',i,'300/300') for i in (10,11,13,14,15,16,17,19,28,29,37,38,49,57,58,59,62,66,67,70,71,74,76,84,85,93,95,98,106,110,112,114,116,118,120,121,122,124,127,128,135,136,141)]+[('wall.jpg',141,'2000/1400'),('wid.jpg',128,'900/1300')]
def g(a):open(d+a[0],'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://picsum.photos/id/{a[1]}/{a[2]}',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
with ThreadPoolExecutor(8) as e:list(e.map(g,L))
print(len(L),'photos')
