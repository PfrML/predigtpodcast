"""Erstellt die statische Player-Seite. Python 3.10+ und Pillow."""
from pathlib import Path
from base64 import b64encode
from io import BytesIO
from PIL import Image,ImageOps
from urllib.request import urlopen
from urllib.parse import urlparse
import email.utils,xml.etree.ElementTree as ET,json,os,sys,concurrent.futures
from zoneinfo import ZoneInfo
os.chdir(Path(__file__).parent)
feed='https://feeds.soundcloud.com/users/soundcloud:users:822287377/sounds.rss'
def get(url,limit):
 with urlopen(url,timeout=60) as r:
  data=r.read(limit+1)
  if len(data)>limit:raise ValueError('Datei zu groß')
  return data
def img(data,sz):
 im=ImageOps.exif_transpose(Image.open(BytesIO(data))).convert('RGB')
 im.thumbnail((sz,sz),Image.Resampling.LANCZOS)
 out=BytesIO();im.save(out,'JPEG',quality=87,optimize=True)
 return 'data:image/jpeg;base64,'+b64encode(out.getvalue()).decode()
def valid(url,host):
 u=urlparse(url);return u.scheme=='https' and u.hostname==host
def cover(e,size):
 try:
  url=e.find('{*}image').get('href')
  if valid(url,'i1.sndcdn.com'):return img(get(url,12000000),size)
 except Exception as ex:print('Ersatzbild:',ex,file=sys.stderr)
 return ''
import hashlib
raw=get(feed,5000000)
ch=ET.fromstring(raw).find('channel')
if ch is None or not ch.findall('item'): raise ValueError('Keine Folgen im Feed')
digest=hashlib.sha256()
for node in [ch.find('{*}image'),*ch.findall('item')[:30]]:
 if node is not None:digest.update(ET.tostring(node))
for name in ['vorlage.html','cover.jpg','aktualisieren.py']:
 digest.update(Path(name).read_bytes())
stamp=digest.hexdigest()
if os.getenv('GITHUB_EVENT_NAME')=='schedule' and Path('stand.txt').exists() and Path('stand.txt').read_text().strip()==stamp:
 print('Keine Änderungen im Podcast')
 sys.exit(0)
logo=cover(ch,250) or 'cover.jpg'
def episode(pair):
 i,e=pair
 url=e.find('enclosure').get('url');link=e.findtext('link')
 if not valid(url,'feeds.soundcloud.com') or not valid(link,'soundcloud.com'):raise ValueError('Unerwartete Adresse')
 date=email.utils.parsedate_to_datetime(e.findtext('pubDate')).astimezone(ZoneInfo('Europe/Vienna'))
 title=e.findtext('title').split('|')
 return dict(title=title[0].strip(),detail=' · '.join(x.strip().removeprefix('Predigt zum ') for x in title[1:]),date=date.strftime('%d.%m.%Y'),text=(e.findtext('description') or '').strip(),duration=e.findtext('{*}duration','').removeprefix('00:'),url=url,link=link,art=cover(e,640 if i<5 else 375) or logo)
with concurrent.futures.ThreadPoolExecutor(5) as pool:items=list(pool.map(episode,enumerate(ch.findall('item')[:30])))
if not items:raise ValueError('Feed leer')
def js(x):return json.dumps(x,ensure_ascii=False).replace('<','\\u003c')
html=Path('vorlage.html').read_text().replace('LOGO_SRC',logo).replace('EP_DATA',js(items)).replace('OFFLINE_DATA',js(''))
Path('index.tmp').write_text(html);Path('index.tmp').replace('index.html')
print(len(items),'Folgen')
Path("neu.txt").write_text(stamp+"\n")
if os.getenv("GITHUB_OUTPUT"):
 with open(os.environ["GITHUB_OUTPUT"],"a") as out: print("publish=true",file=out)
