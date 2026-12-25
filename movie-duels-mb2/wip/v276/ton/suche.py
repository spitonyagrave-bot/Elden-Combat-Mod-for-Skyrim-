import sys,re,json,urllib.parse,subprocess,html
from concurrent.futures import ThreadPoolExecutor
def g(u): return subprocess.run(['curl','-gsL','-m','40','-A','Mozilla/5.0',u],capture_output=True).stdout.decode('utf8','replace')
def fs(q):
    t=g('https://freesound.org/search/?f=license%3A%22Creative+Commons+0%22&s=Rating+%28highest+first%29&q='+urllib.parse.quote_plus(q)); o=[]
    for m in re.finditer(r'<div[^>]*class="[^"]*bw-player[^"]*"[^>]*>',t,re.S):
        d=dict(re.findall(r'data-([\w-]+)="([^"]*)"',m[0])); o.append((d.get('sound-id'),html.unescape(d.get('title','')),d.get('duration','')[:6],d.get('mp3','')))
    return o
def cm(q):
    t=json.loads(g('https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=12&prop=imageinfo&iiprop=url|extmetadata|size&format=json&gsrsearch='+urllib.parse.quote(q+' filetype:audio')) or '{}'); o=[]
    for p in t.get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0]; o.append((p['title'][5:],i['extmetadata'].get('LicenseShortName',{}).get('value'),i.get('duration'),i['url']))
    return o
def bs(q):
    t=g('https://bigsoundbank.com/search?q='+urllib.parse.quote_plus(q)); return sorted(set(re.findall(r'href="[^"]*?/?([\w-]+-s\d+\.html)"',t)))
def eins(q):
    try: r=[(x[0],x[2],x[1][:95],x[3].split('/')[-1]) for x in fs(q) if x[0]][:12]
    except Exception as e: r=[('FEHLER',repr(e))]
    return q,r
with ThreadPoolExecutor(3) as ex:
    for q,r in ex.map(eins,sys.argv[1:]):
        print('##',q); [print('  ',*x) for x in r]
