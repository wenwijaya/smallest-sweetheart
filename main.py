import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
def w(s):return re.findall(r'[^\W_]+',s)
def n(s):return[x for x in w(s)if x[0].isupper()and x!='I']
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in sorted(os.listdir(I)):
 p=os.path.join(I,f)
 if not os.path.isfile(p):continue
 d=json.load(open(p,encoding='utf-8'))
 g={x.lower()for x in w(d['message'])if len(x)>2}
 r=[]
 for h in d['history']:
  if h[:6]=='user: 'and g&{x.lower()for x in w(h[6:])if len(x)>2}:r+=n(h[6:])
 r=list(dict.fromkeys(r))
 s=d['name']+', '+M[d['mood']]+'! '
 if r:s+='thinking of '+', '.join(r)+', '
 s+='here for you.'
 e=list(dict.fromkeys(n(d['message'])))
 open(os.path.join(O,f.rsplit('.',1)[0]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':s,'remember':e[:10]})+'\n')
