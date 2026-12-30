import re,json,subprocess as sp
from concurrent.futures import ThreadPoolExecutor
h=open('yt/videos.html',encoding='utf8').read();J=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S)[1]);V=[]
def w(o):
  if isinstance(o,dict):
    if 'lockupViewModel' in o:
      v=o['lockupViewModel'];s=json.dumps(v,ensure_ascii=False);i=v['contentId']
      if re.fullmatch(r'[\w-]{11}',i):
        t=v['metadata']['lockupMetadataViewModel']['title']['content'];t=re.sub(r'#\S+','',t);t=re.sub(r'\s*\|\s*(\|\s*)*',' | ',t).strip(' |-');d=re.findall(r'"text": "([\d:]+)"',s)
        V.append(dict(id=i,title=t,meta='yugrun',dur=d[0] if d else ''))
      return
    for x in o.values():w(x)
  elif isinstance(o,list):
    for x in o:w(x)
w(J['contents'])
def g(v):
  for q in('maxresdefault','sddefault','hqdefault'):
    f=f"th/{v['id']}.jpg"
    if sp.run(['curl','-sSf','-m','20','-o',f,f"https://i.ytimg.com/vi/{v['id']}/{q}.jpg"],capture_output=True).returncode==0:v['thumb']=f;v['q']=q;return
  v['thumb']=''
list(ThreadPoolExecutor(4).map(g,V));json.dump(V,open('all.json','w'),ensure_ascii=False)
print([(k,v.get('q')) for k,v in enumerate(V)])
