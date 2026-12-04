import json,os,re
W=re.compile(r'\w+').findall
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
d=c['message']
m={y.lower()for y in W(d)}
r=[x for h in c['history']if h[0]>'c'and m&{y.lower()for y in W(h[6:])if y[2:]}for x in W(h[6:])if x[0].isupper()]
json.dump(dict(remember=[x for x in W(d)if x[0].isupper()],reply=f"{c['name']} {'yay hug nap safe rant hype alone game'.split()['hapsadtiranxangexclonbor'.find(c['mood'][:3])//3]} x {' '.join(r)}"),open('/output/'+f[:-2]+'out','w'))