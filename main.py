import json,re,os
W=lambda s:re.findall(r'\w+',s)
L='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
m=d['message']
w={x.lower() for x in W(m) if len(x)>2}
N=lambda s:[x for x in W(s) if x[0].isupper()]
r=[]
for t in d['history']:
 if t[0]=='u'and any(x.lower() in w for x in W(t[6:])if len(x)>2):r+=N(t[6:])
s=d['name']+', '+L[L.index(d['mood'])+1]+'! '+(' '.join(dict.fromkeys(r))+' 'if r else '')+"i'm here."
json.dump({'reply':s,'remember':N(m)},open('/output/'+f[:-2]+'out','w'))