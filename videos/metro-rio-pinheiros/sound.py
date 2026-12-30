# Trilha e efeitos próprios, sintetizados. Uso: sound.py <pasta dos blocos mp3> <tempos.json> <saida.wav>
import numpy as np, wave, sys, subprocess, json, re, unicodedata
SR=44100;TT=json.load(open(sys.argv[2]));TOT=TT['fim']+4;N=int(TOT*SR);rng=np.random.default_rng(11)
M=np.zeros((N+SR*10,2),np.float32);F=M.copy()
nz=lambda s:re.sub('[^a-z0-9 -]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
WW=[(nz(w),t) for w,t in TT['w']];B=[0]+TT['inicio']
def at(p,b):
    q=nz(p).split()
    for i in range(len(WW)-len(q)+1):
        if WW[i][1]>=B[b]-.05 and all(WW[i+j][0]==q[j] for j in range(len(q))): return WW[i][1]
    raise SystemExit('sem palavra '+p)
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def filt(x,lo,hi):
    n=len(x);X=np.fft.rfft(x);q=np.fft.rfftfreq(n,1/SR);return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),n)
def add(Bf,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=len(Bf):return
    n=min(len(x),len(Bf)-i);Bf[i:i+n,0]+=x[:n]*g*(1-max(0,pan));Bf[i:i+n,1]+=x[:n]*g*(1+min(0,pan))
noise=lambda n:rng.standard_normal(n)
_p={}
def pad(ms,d,br=1100):
    k=(ms,round(d,2),br)
    if k not in _p:
        t=T(d);e=np.minimum(1,t/1.6)*np.minimum(1,(d-t)/1.8);_p[k]=filt(sum(np.sin(2*np.pi*hz(m)*(1+c)*t+m)+.35*np.sin(4*np.pi*hz(m)*(1+c)*t)+.12*np.sin(6*np.pi*hz(m)*t) for m in ms for c in(-.0018,.0018)),40,br)*e/len(ms)
    return _p[k]
def pluck(m,b=2.8):
    t=T(2);return sum(np.sin(2*np.pi*hz(m)*k*t)*np.exp(-t*(b+2*k))/k**1.7 for k in range(1,6))*np.minimum(1,t/.006)
def bass(m,d): t=T(d);return np.tanh(1.5*np.sin(2*np.pi*hz(m)*t))*np.minimum(1,t/.015)*np.minimum(1,(d-t)/.08)
def kick(): t=T(.4);return np.sin(2*np.pi*(44*t+3.2*(1-np.exp(-26*t))))*np.exp(-t*8)
def tick(): t=T(.05);return filt(noise(len(t)),3000,9000)*np.exp(-t*90)
KK=kick();TK=tick()
# partes: (acordes, batida, arpejo, força, brilho)
Dm=(50,57,62,65);Bb=(46,53,58,65);Fa=(53,57,60,65);Do=(48,55,60,64);Gm=(43,55,58,62);Am=(45,57,60,64);A7=(45,55,61,64)
P={1:([Dm,Bb,Fa,Do],.45,1,1,1200),2:([Fa,Dm,Bb,Do],.0,1,.9,1300),3:([Dm,Fa,Do,Gm],1,1,1,1300),4:([Dm,Gm,Bb,A7],.6,.6,1,900),5:([Dm,Bb,Gm,A7],1,1,1,1200),6:([Bb,Do,Dm,Fa],1,1,1,1400),7:([Fa,Do,Dm,Bb],.0,1.1,1,1500),8:([Dm,(50,57,62),Bb,(50,57,62)],0,0,.55,600),9:([Bb,Fa,Do,Dm],.7,1.1,1.05,1500)}
BT=60/92;BAR=4*BT
for p in range(1,10):
    a=B[p]-(.5 if p>1 else 0);z=(B[p+1]-.5) if p<9 else TOT;ch,bt,ar,g,br=P[p];n=max(1,round((z-a)/BAR/2));bar=(z-a)/n   # 2 compassos por acorde
    q=bar/8
    for i in range(n):
        t=a+i*bar;c=ch[i%len(ch)];add(M,pad(c,bar+1.7,br),max(0,t-.2),.26*g);add(M,pad((c[0]-12,),bar+1.7,br),max(0,t-.2),.2*g)
        intro=i==0 and p>1
        if ar:
            up=[x+12 for x in c]+[c[1]+24 if len(c)>1 else c[0]+24]
            for j in range(16 if bt else 8):
                st=q/2 if bt else q
                if intro and j<4: continue
                add(M,pluck(up[(j*3+i)%len(up)]),t+j*st,(.05 if bt else .075)*ar,(-1)**j*.45)
        if bt and not intro:
            for j in range(8):
                if j%2==0: add(M,KK,t+j*q,.42*bt)
                add(M,TK,t+j*q+q/2,.16*bt,.2);add(M,bass(c[0]-12 if c[0]>=48 else c[0],q*.8),t+j*q,.10*bt)
# ── efeitos ──
def boom(d=3): t=T(d);return (np.tanh(1.5*np.sin(2*np.pi*(38*t+2.6*(1-np.exp(-16*t))))*np.exp(-t*2.6))+filt(noise(len(t)),50,650)*np.exp(-t*2.4)*1.5*np.minimum(1,t/.004))*np.minimum(1,(d-t)/.3)
def band(d,lo,hi,a=.4): t=T(d);return filt(noise(len(t)),lo,hi)*np.minimum(1,t/a)*np.minimum(1,(d-t)/a)
def swish(d=1.4,lo=200,hi=1300): t=T(d);return filt(noise(len(t)),lo,hi)*np.sin(np.pi*t/d)**2
def hit(): t=T(.6);return np.sin(2*np.pi*(68*t+2.2*(1-np.exp(-20*t))))*np.exp(-t*7)
def ping(m=76): t=T(1.2);return (np.sin(2*np.pi*hz(m)*t)+.3*np.sin(4*np.pi*hz(m)*t))*np.exp(-t*5)*np.minimum(1,t/.004)
def metal(): t=T(.7);return sum(np.sin(2*np.pi*q*t)*np.exp(-t*w) for q,w in((294,9),(521,12),(846,19)))*np.minimum(1,t/.003)
def train(d=3): t=T(d);r=filt(noise(len(t)),60,420)*np.sin(np.pi*t/d)**1.5;k=np.zeros(len(t));[k.__setitem__(slice(int(x*SR),int(x*SR)+2200),k[int(x*SR):int(x*SR)+2200]+hit()[:2200]*.35) for x in np.arange(.3,d-.3,.31)];return r+k*np.sin(np.pi*t/d)
def drop(): d=T(.12);f0=700+rng.random()*900;return np.sin(2*np.pi*(f0*d+1800*d*d))*np.exp(-d*38)
def drill(d=.5): t=T(d);return filt(noise(len(t)),180,1500)*(.5+.5*np.sign(np.sin(2*np.pi*31*t)))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.08)
def motor(d): t=T(d);return (filt(noise(len(t)),30,170)*1.5+.25*np.sin(2*np.pi*43*t)+.12*np.sin(2*np.pi*86*t))*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4)
def rocks(t0,d,n,g=.4):
    for i in range(n): t=T(.2);add(F,filt(noise(len(t)),120,900)*np.exp(-t*26),t0+rng.random()**1.5*d,g*rng.random(),rng.random()-.5)
def tac(t,g=.3): add(F,hit()[:int(.2*SR)]*np.linspace(1,0,int(.2*SR)),t,g);add(F,TK,t,g*.8)
def bum(t,g=.6): add(F,boom(),t,g)
def longe(ts,g=.2):
    for i,x in enumerate(ts): add(F,boom(1.6),x,g,.4*(-1)**i)
add(F,band(7.4,60,420,1),0,.3);add(F,train(3),4.6,.8)
a=at('E quase',1);z=at('Quando ele',1);add(F,motor(z-a),a,.6);add(F,hit(),at('Não foi',1),.8)
bum(at('explosivo',1));x0=at('Debaixo',1)+.2;x1=at('Para entender',1)-.6;longe([x0+i*(x1-x0)/5 for i in range(5)])
add(F,swish(1.8),at('cortar',1),.8)
r=at('abrir um ralo',2)
for i in range(44): add(F,drop(),r+i*.075+rng.random()*.05,.06,rng.random()-.5)
rocks(at('em alguns pontos',2),2.2,18,.2);s=at('Uma broca',2);add(F,motor(2.1),s,.5);add(F,drill(1.9),s,.22);add(F,swish(2.2,300,2200),s+2.5,.4);[add(F,ping(72+4*i),s+3+i*.6,.10) for i in range(3)]
b=at('É como furar',2);add(F,swish(1.4,150,900),b+.6,.4);t=T(.12);add(F,np.sin(2*np.pi*(300*t+1500*t*t))*np.exp(-t*20),at('descobrir o',2)-.1,.35)
x=at('Só que o canudo',2);[add(F,drill(.7),x+i*.4,.18,(-1)**i*.5) for i in range(2)];add(F,ping(62),at('O que existe',2)+.3,.16);add(F,ping(61),at('deduzir',2),.14)
b=at('Então a regra',2);e=at('O projeto ficou',2);[tac(b+.8+i*(e-b-1.6)/8,.22) for i in range(8)]
p=at('enterrar',2);add(F,motor(2.6),p-.3,.6);add(F,train(2.6),at('passar o trem',2)-.4,.7);add(F,hit(),at('Guarde esse',2),.8)
a=at('O tatuzão é',3);z=at('Parece perfeito',3);add(F,motor(z-a),a,.55)
for n in range(12):                                                             # ritmo da máquina: anel a cada 5 s
    q=a-3+n*5
    if a<q+3<z: [add(F,metal(),q+2.9+i*.62,.06) for i in range(4)];add(F,swish(1.6,80,500),q+5,.35)
add(F,swish(1.2),a+.9,.6);add(F,hit(),at('Então por',3),.6);add(F,motor(5),z,.4)
a=at('Para o tatuzão',4);z=at('O consórcio',4);add(F,motor(z-a),a,.7);[add(F,metal(),a+rng.random()*(z-a),.05) for i in range(16)];rocks(a,z-a,26,.25)
add(F,swish(1.8,80,600),at('descer mais',4),.7);add(F,hit(),at('disse não',4)+.3,1)
b=at('Pelas contas',4);q=at('quarenta e dois',4);[add(F,TK,b+.2+i*(q-b-.2)/21,.35) for i in range(21)];q=at('sessenta e quatro',4)-.5;[tac(q+i*.1,.25) for i in range(22)]
bum(at('explosivo',4)+.35,.7);add(F,motor(1.6),at('Saiu a',4),.5)
z=at('na prática',5);[add(F,ping(65+[0,2,4,7,9,12][i]),z+i*.28,.09) for i in range(6)]
a=at('fura a parede',5);[add(F,drill((at('São dezenas',5)+1.2-a)/7-.06),a+i*(at('São dezenas',5)+1.2-a)/7,.42) for i in range(7)]
a=at('São dezenas',5)+1.3;z=at('Depois vem',5)-.5;[add(F,TK,a+i*(z-a)/22,.3) for i in range(22)]
a=at('Depois vem',5)+.4;z=at('as cargas',5)+.6;[tac(a+i*(z-a)/18,.12) for i in range(18)]
A=at('As do meio',5)+.7;f=at('As de fora',5)+.9;bum(A,.4);[bum(f+i*.7,.42+.07*i) for i in range(4)];rocks(f+.3,4,40,.45)
b=at('arranca',5);bum(b,.35);rocks(b+.4,1.6,16,.3)
add(F,band(at('Depois entram',5)-at('entra a',5)+1,200,900,.8),at('entra a',5),.5);a=at('Depois entram',5);add(F,motor(5),a-.4,.6);rocks(a+.9,3,26,.45)
a=at('já enche',5);z=at('E agora começa',5);[(add(F,hit(),a+i*(z-a-.7)/10,.35),rocks(a+i*(z-a-.7)/10,.3,4,.4)) for i in range(10)]
a=at('E agora começa',5);z=at('Então entram',5);[add(F,TK,a+i*.5,.55) for i in range(int((z-a)/.5))]
[add(F,metal(),z+.35+i*.45,.12) for i in range(3)];a=at('E por cima',5)+.9;z=at('Pronto',5);add(F,band(z-.3-a,500,2600,.25),a,.24)
u=at('Agora faz',5);e=at('Mas falta',5)-.4;longe([u+i*(e-u)/6 for i in range(6)],.2)
c=at('torneira',5);z=at('Por isso em',5);add(F,band(z-c+.4,300,2400,.5),c-.2,.25);[add(F,drop(),c-2+i*.11,.05,rng.random()-.5) for i in range(30)]
a=at('faz furos',5);z=at('Se um deles',5);add(F,drill(z-a-1.2),a,.3);add(F,motor(z-a),a,.4);p=at('Os operários',5);add(F,band(p-z+1.6,300,2800,.4),z+.4,.32);add(F,hit(),at('a obra para',5),1);add(F,band(4.6,60,500,.6),at('injetam',5),.45)
e=at('Só depois abrem',5)+.4;q=B[6]-.5;longe([e+i*(q-e)/4 for i in range(4)],.22)
a=at('um metro e meio',6)-1.6;z=at('O trecho do',6);add(F,motor(z-a),a,.5)
a=at('Nesse ritmo',6);z=at('E a pedra',6);[add(F,TK,a+(i/60)**.75*(z-a-.6),.28) for i in range(60)]
a=z;z=at('mais de quatro',6)+1.4;add(F,motor(z-a),a,.6);add(F,swish(4,60,700),z-4,.7);add(F,hit(),z-.2,.6)
a=at('Tudo isso subia',6);add(F,motor(4.6),a,.4);add(F,band(5,60,420,.5),a,.3)
a=at('Uma turma',6);b=at('Outra vinha',6);z=at('Em dezembro',6);longe([a+i*(z-a)/7 for i in range(1,8)]+[b+i*(z-b)/7 for i in range(1,8)],.17)
c=at('Quando essa',6)+.35;bum(c,.75);rocks(c+.4,2,30,.45);w=at('para atravessar',6);[add(F,filt(noise(int(.08*SR)),150,1200)*np.linspace(1,0,int(.08*SR))**2,w+i*.24,.3,(-1)**i*.3) for i in range(16)]
g=at('Empilhe',7);z=at('sessenta',7);[tac(g+(i/30)**.8*(z-g),.24) for i in range(30)];add(F,hit(),z+.1,.8)
g=at('É como estacionar',7)+.4;z=at('num espaço',7);[(add(F,metal(),g+i*(z-g)/40,.035),tac(g+i*(z-g)/40,.16)) for i in range(40)]
add(F,hit(),at('Não sozinha',7),.7);add(F,swish(3.4,120,900),at('procura outro',7),.5);[add(F,ping(65+x),at('um arco',7)+i*.35,.13) for i,x in enumerate((0,4,7))]
g=at('É o mesmo',7);[tac(g+.1+i*.17,.3) for i in range(7)];add(F,hit(),g+2.1,.6)
g=at('E tem um',7);add(F,motor(4.5),g,.4);g=at('Por isso medidores',7);[add(F,ping(84),g+.6+i*.1,.045,(-1)**i*.4) for i in range(15)];[add(F,ping(81),at('mostrar se',7)+i*.8,.07) for i in range(5)]
add(F,band(at('E uma estação',8)-B[8]+.5,60,420,1),B[8]-.3,.25);t=T(3);add(F,np.sin(2*np.pi*36*t)*np.exp(-t*1.2)*np.minimum(1,t/.02),at('Na sexta',8),.4)
s=at('Sete pessoas',8);[add(F,ping(62),s+i*.257,.07) for i in range(7)]
z=at('Já o Instituto',8)+.1;e=at('E o presidente',8)+.2;[tac(z+(i+.85)*(e-z)/11,.14) for i in range(11)]
add(F,swish(1.6),B[9]-.1,.5);a=at('Saiu da',9);add(F,motor(3),a,.45)
q=at('E o método',9);longe([q+1.2,q+2.9,q+4.6],.32);add(F,train(4.4),at('Então na',9)+.4,.8);add(F,train(4),at('Tem um rio',9)+.5,.7);q=at('Qual obra',9);add(F,swish(1.8),q,.7);add(F,ping(77),q+.2,.12);add(F,train(3),q+3.2,.5)
M=M[:N];F=F[:N];tt=np.arange(N,dtype=np.float32)/SR
hb=at('Sete pessoas',8);env=np.interp(tt,[0,.4,B[8]-.8,B[8]+1,hb-.5,hb+1,B[9]-1,B[9]+.6,TOT-2.2,TOT],[.0,1,1,.75,.75,.45,.6,1,1,0])
M*=env[:,None];F*=np.interp(tt,[0,.2,TOT-1.2,TOT],[0,1,1,0])[:,None]
v=np.zeros(N,np.float32)
for i,t0 in enumerate(TT['inicio']):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f'{sys.argv[1]}/bloco{i+1}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32).copy();x/=np.sqrt(np.mean(x[np.abs(x)>.02]**2));k=int(t0*SR);n=min(len(x),N-k);v[k:k+n]+=x[:n]
h=441;m=N//h;e=np.sqrt((v[:m*h]**2).reshape(m,h).mean(1));e=np.convolve(e,np.ones(28)/28,'same');k=np.interp(tt,(np.arange(m)+.5)*h/SR,e);duck=(1-.42*np.clip(k,0,1)).astype(np.float32)
r=lambda a:np.sqrt(np.mean(a**2));print('rms',r(M),r(F))
y=v[:,None]*.16+M*(.026/r(M))*duck[:,None]+F*(.026/r(F))*duck[:,None]
y=np.tanh(y*1.1);y*=.8/np.abs(y).max()
w=wave.open(sys.argv[3],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
# folga da voz sobre o fundo, por parte
bg=(M*(.026/r(M))+F*(.026/r(F)))*duck[:,None]
for p in range(1,10):
    a=int(B[p]*SR);z=int((B[p]+TT['dur'][p-1])*SR);print(p,'voz-fundo dB',round(20*np.log10(r(v[a:z]*.16)/r(bg[a:z])),1),'pico fundo 1s',round(20*np.log10(.16*r(v[a:z])/max(r(bg[i:i+SR]) for i in range(a,z,SR))),1))
