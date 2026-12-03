import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:list(dict.fromkeys(w for w in W(s)if w[0].isupper()))
D={'happy':'yay','sad':'hug','tired':'cozy','anxious':'calm','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f[-3:]=='.in':
  d=json.load(open(I+'/'+f));m=d['message']
  w={x.lower()for x in W(m)if len(x)>2}
  n=list(dict.fromkeys(y for x in d['history']if x[0]=='u'for l in[x[6:]]if set(map(str.lower,W(l)))&w for y in N(l)))
  r=f"oh {d['name']}, {D[d['mood']]}! {' '.join(n)}. more."
  json.dump({'reply':r,'remember':N(m)},open(O+'/'+f[:-3]+'.out','w'))
