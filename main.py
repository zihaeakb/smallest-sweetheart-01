import json,os,re
W=re.compile(r'\w+').findall
def n(s):return[x for x in W(s)if x[0].isupper()]
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
d=c['message']
m={x.lower()for x in W(d)}
r=[x for h in c['history']if h[0]>'c'and m&{y.lower()for y in W(h[6:])if y[2:]}for x in n(h[6:])]
M=dict(zip('hap sad tir anx ang exc lon bor'.split(),'yay hug nap safe vent hype alone game'.split()))
s=f"{c['name']}, {M[c['mood'][:3]]}! tell me more about that, {', '.join(r)}."
json.dump({'reply':s,'remember':n(d)},open('/output/'+f[:-3]+'.out','w'))
