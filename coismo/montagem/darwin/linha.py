import json
D=json.load(open('d.json'));I=D['ini'];c=[0]+[round(x-.12,3) for x in I[1:]]+[D['dur']];fps=[10,8,8,8,9,11,11,8,9,8,10,10,8,7]
pl=[dict(id=str(i),a=c[i],b=c[i+1],n=round((c[i+1]-c[i]+.35)*fps[i])+1) for i in range(14)];json.dump(pl,open('planos.json','w'));print(sum(p['n'] for p in pl))
for p in pl:i=int(p['id']);print(i,p['n'],[(w,round((t-p['a'])/(p['b']-p['a']+.35),2)) for w,t in zip(json.load(open('plan.json'))['beats'][i]['text'].split(),D['wt'][i])])
