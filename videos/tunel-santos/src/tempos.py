import json,subprocess
R='/home/claude/stickfigure-videos/videos/tunel-santos/';W='/home/claude/rev/test/reverse-engineer-video/work/tunel/';K=11
P=json.load(open(R+'palavras_final.json'));P=P if isinstance(P,list) else P['w']
d=[float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{W}audio/bloco{i}.mp3'],capture_output=True,text=True).stdout) for i in range(1,K+1)]
ob=[0];[ob.append(ob[-1]+x+.4) for x in d]
ini=[.2];[ini.append(round(ini[-1]+x+(1.0 if i!=99 else 1.1),3)) for i,x in enumerate(d[:-1])]
w=[]
for p in P:
    b=max(i for i in range(K) if p['t0']>=ob[i]-.15);w.append([p['w'],round(p['t0']-ob[b]+ini[b],2)])
T=dict(inicio=ini,dur=d,fim=round(ini[-1]+d[-1],3),w=w);json.dump(T,open(W+'tempos.json','w'),ensure_ascii=False);json.dump(T,open(R+'tempos.json','w'),ensure_ascii=False)
open(W+'src/tempos.js','w').write('export default '+json.dumps(T,ensure_ascii=False))
print(ini,T['fim'],len(w));B=[t.split() for t in open(R+'roteiro.txt').read().split('###')]
for i in range(K):
    q=[x for x in w if ini[i]-.1<=x[1]<ini[i]+d[i]+.5];print(i+1,len(B[i]),len(q),q[0],q[-1],round(ini[i]+d[i],2))
