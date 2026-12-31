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
P={1:([Dm,Bb,Fa,Do],.6,1,1,1250),2:([Fa,Dm,Bb,Do],.9,1,.95,1350),3:([Dm,Gm,Bb,A7],.4,.8,.95,1000),4:([Dm,Fa,Do,Gm],1,1,1,1300),5:([Bb,Fa,Do,Dm],.7,1.1,1,1400),6:([Dm,Bb,Gm,A7],1,1,1,1250),7:([Dm,Gm,Bb,A7],.9,1.05,1.05,1300),8:([Fa,Do,Dm,Bb],.95,1.1,1,1450),9:([Dm,Bb,Fa,Do],.0,.6,.8,850),10:([Bb,Fa,Do,Dm],.7,1.1,1.05,1500)}
BT=60/92;BAR=4*BT
for p in range(1,11):
    a=B[p]-(.5 if p>1 else 0);z=(B[p+1]-.5) if p<10 else TOT;ch,bt,ar,g,br=P[p];n=max(1,round((z-a)/BAR/2));bar=(z-a)/n   # 2 compassos por acorde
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

def agua(d,lo=250,hi=2400,a=.5): return band(d,lo,hi,min(a,d/3))
def gorg(d): t=T(d);return filt(noise(len(t)),200,1100)*(.55+.45*np.sin(2*np.pi*7*t+2*np.sin(2*np.pi*1.3*t)))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def sob(d=1.6): t=T(d);f=180+520*(t/d)**1.5;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**1.2
def tique(t0,t1,n,g=.28):
    for i in range(n): add(F,TK,t0+(t1-t0)*i/n,g)
def ini(n): return B[n]-.35
def cama(x,t0,t1,g): 
    if t1-t0>.8: add(F,x(t1-t0),t0,g)
def chuva(d): return filt(noise(int(d*SR)),1400,7000)*np.minimum(1,T(d)/1.2)*np.minimum(1,(d-T(d))/1.2)
def trov(t,g=.5): 
    k=T(3.2);add(F,filt(noise(len(k)),30,260)*np.exp(-k*1.3)*(1+.7*np.sin(2*np.pi*3.1*k))*np.minimum(1,k/.05)*2,t,g)
mar=lambda d:agua(d,140,1300);fund=lambda d:agua(d,60,420)
def vent(d,k=1): t=T(d);return filt(noise(len(t)),180,1100)*(.6+.4*np.sin(2*np.pi*.31*t+1))*np.minimum(1,t/.6)*np.minimum(1,(d-t)/.6)*k
def martelo(t0,t1,p,g=.1):
    for i,x in enumerate(np.arange(t0,t1,p)): add(F,metal(),x+rng.random()*.08,g,(-1)**i*.5)
def jato(t,d=6): k=T(d);add(F,filt(noise(len(k)),120,1500)*np.sin(np.pi*np.minimum(1,(k%d)/d))*(.5+.5*np.minimum(1,k/1.5)),t,.55,-.3)
def apito(t,g=.12): k=T(1.6);add(F,(np.sin(2*np.pi*147*k)+.6*np.sin(2*np.pi*185*k)+.3*np.sin(2*np.pi*294*k))*np.minimum(1,k/.12)*np.minimum(1,(1.6-k)/.4),t,g)
def pingos(a,b,n,g=.13): [add(F,drop(),a+rng.random()*(b-a),g,rng.random()-.5) for _ in range(n)]
def guin(d): return filt(noise(int(d*SR)),30,200)*np.minimum(1,T(d)/.4)*np.minimum(1,(d-T(d))/.4)*1.4+.1*np.sin(2*np.pi*62*T(d))*np.minimum(1,T(d)/.4)*np.minimum(1,(d-T(d))/.4)
# 1
z=ini(2);a1=at('Um caixão',1);a2=at('Ele ficou',1);a3=at('Carregou',1);a4=at('E numa noite',1);a5=at('Hoje você',1);a6=at('Por que alguém',1);a7=at('Porque neste',1);a8=at('E porque',1)
cama(mar,0,a4,.4);cama(guin,0,a4,.4);apito(.15,.1);add(F,hit(),at('um barco',1),.8);add(F,swish(1.2,150,1100),a1-.2,.5);[add(F,TK,a2+.4+i*.33,.3) for i in range(5)];add(F,boom(1.5),a3+.2,.4)
bum(a4,.7);cama(guin,a4,a5,.9);martelo(a4+.5,a5,.62,.12);pingos(a4+.3,a5,70);cama(lambda d:agua(d,300,3000),a4,a5-.8,.3);add(F,hit(),at('vinte andares',1),.8)
add(F,swish(.8,300,2000),a5-.2,.5);cama(vent,a5,a8,.22);[add(F,swish(.9,200,1500),a5+.3+i*.6,.22,(-1)**i*.6) for i in range(3)];add(F,ping(62),a7,.12);q=at('os jeitos',1);[bum(x,.4) for x in(a7+1.1,q+1.6)]
cama(fund,a8,z,.6);t=T(z-a8);add(F,filt(noise(len(t)),50,240)*(t/t[-1])**1.5,a8,.8);[add(F,metal(),x,.13) for x in(a8+1.2,a8+2.3,a8+3.1)]
# 2
b1=at('A Marinha',2);b2=at('A Aeronáutica',2);b3=at('Sobraram doze',2);b4=at('A ponte inteira',2);b5=at('Agora pense',2);b6=at('Aqui não dava',2);b7=at('Encher de',2);b8=at('Os navios',2);b9=at('A única',2);b10=at('Só que ninguém',2);b11=at('E antes',2)
cama(mar,z,b11,.28);apito(z+.3,.13);jato(z+.6,5);add(F,sob(1.1),b1+.8,.13);add(F,hit(),at('sessenta metros',2),.5);jato(b2+.6,5.5);add(F,sob(1.1),at('setenta e dois',2)-.4,.14);add(F,hit(),at('setenta e dois',2),.5);bum(at('doze metros',2),.5);cama(guin,b4,b5,.7);add(F,boom(1.4),b4+1.8,.5)
add(F,swish(2,80,700),b5+.5,.5);jato(b6-.4,4.5);bum(at('entraria',2),.5);[add(F,boom(1),b7+i*.2,.35,(i-2)/4) for i in range(5)];apito(b8+.1,.12);add(F,swish(1.4,120,900),b8+.7,.5);add(F,sob(1),at('trezentos metros',2)-.3,.13)
cama(guin,b9,b9+2.6,.8);bum(b9+2.4,.5);add(F,ping(74),b10+.6,.13);add(F,swish(2,60,600),b11,.6);cama(fund,b11,ini(3),.5)
# 3
z=ini(3);c1=at('Embaixo de uns',3);c2=at('A rocha firme',3);c3=at('Apoiar uma',3);c5=at('Até alguém',3);c6=at('Então cada',3);c7=at('E era preciso',3);c8=at('Em março',3);c9=at('Montaram',3);c10=at('e começaram',3);c11=at('Faltava pouco',3);c12=at('A perna rompeu',3);c13=at('Morreram',3);c14=at('A obra parou',3);c15=at('E a pergunta',3)
cama(fund,z,c3,.7);cama(gorg,z,c3,.1);[add(F,hit(),x,.5) for x in(at('vinte metros',3),at('lama e areia',3),at('A rocha',3))];q=at('espetar',3);add(F,swish(.8,400,2200),q-.6,.35);add(F,filt(noise(int(.35*SR)),200,1500)*np.exp(-T(.35)*12),q+.3,.4);add(F,swish(.7,200,1400),c5+.3,.4);tac(c5+1.5,.5);add(F,metal(),c5+1.6,.12)
cama(guin,c6,c8,.7);cama(fund,c6,c8,.6);[add(F,boom(1),c6+.5+i*.42,.3,(-1)**i*.4) for i in range(6)];add(F,hit(),at('até a rocha',3)+.4,.6);cama(mar,c8,c12,.25);martelo(c9,c10,.5,.12);cama(lambda d:agua(d,250,2600),c10,c12,.45);cama(gorg,c10,c12,.2);tique(c10+.5,c12-.2,40,.2)
t=T(c12-c11+.1);add(F,filt(noise(len(t)),40,220)*(t/t[-1])**2,c11,1);[add(F,metal(),c11+x,.16) for x in(.3,.8,1.15,1.4)]
X=c12+.2;bum(X,1.4);[add(F,boom(1.6),X+.1+i*.22,.5-.04*i,(-1)**i*.4) for i in range(7)];rocks(X,2,50,.5);add(F,agua(3.6,70,2600,.3),X+.9,1.0)
t=T(3);[add(F,(np.sin(2*np.pi*hz(50)*t)+.5*np.sin(2*np.pi*hz(57)*t))*np.exp(-t*1.1)*np.minimum(1,t/.01),x,.28) for x in(c13+.1,at('cinco operários',3))]
cama(vent,c14,c15,.35);cama(mar,c14,c15,.2);cama(fund,c15,ini(4),.8);add(F,sob(1.4),at('como furar',3),.14)
# 4
z=ini(4);d3=at('Aí ela',4);d4=at('e se levanta',4);d5=at('De cima dela',4);d6=at('Ele gira',4);d7=at('O tubo segura',4);d8=at('Por dentro',4);d9=at('Ela mastiga',4);d10=at('E aqui vem',4);d12=at('Depois entra',4);d13=at('E o concreto',4);d15=at('Ele enche',4);d16=at('Isso é',4);d17=at('Cada pilar',4);d18=at('Agora a ponte',4);d19=at('Faltava o vazio',4)
cama(mar,z,d5,.3);cama(guin,z,d3,.6);apito(z+.5,.09);cama(guin,d3,d5,1);martelo(d3,d5,.55,.1);bum(at('no fundo',4),.6);add(F,agua(1.6,200,2200,.4),d4,.5);cama(guin,d5,d8,.8);[add(F,filt(noise(int(.9*SR)),90,700)*np.sin(np.pi*T(.9)/.9)[:int(.9*SR)],d6+i*1.31,.6,(-1)**i*.4) for i in range(int((d8-d6)/1.31))]
cama(fund,d8,d10,.6);cama(guin,d8,d10,.8);n=int((d10-d9)/.5);[add(F,drill(.48),d9+i*.5,.5) for i in range(n)];rocks(d9,d10-d9,40,.4);cama(gorg,d10,d12,.4);cama(fund,d10,d12,.5);[add(F,filt(noise(int(1.3*SR)),500,2600)*np.sin(np.pi*T(1.3)/1.3)[:int(1.3*SR)],d10+.5+i*2.6,.22) for i in range(int((d12-d10)/2.6))]
martelo(d12,d13,.4,.14);cama(guin,d12,d13,.6);cama(lambda d:agua(d,90,800),d13,d16,.45);cama(gorg,d13,d16,.25);add(F,sob(1.3),d15,.12);add(F,hit(),d16,.6);[add(F,boom(.9),d17+i*.16,.28,(i%7-3)/5) for i in range(14)];bum(d18-.6,.5);cama(vent,d18,ini(5),.25);add(F,sob(1.2),d19+.2,.14)
# 5
z=ini(5);e1=at('No Rio',5);e2=at('Três pedaços',5);e3=at('E um menor',5);e4=at('Só que os',5);e5=at('Que barco',5);e6=at('Aí alguém',5);e7=at('E o que é',5);e8=at('Um casco',5);e9=at('Então pintaram',5);e10=at('Dividiram',5);e11=at('Colocaram',5);e12=at('E desceram',5);e13=at('O meio da ponte',5)
cama(mar,z,e1,.45);cama(guin,z,e1,.5);apito(z+.4,.13);tique(at('de navio',5),at('oito viagens',5)+.2,8,.4);cama(lambda d:filt(noise(int(d*SR)),2200,7000)*(.5+.5*np.sign(np.sin(2*np.pi*11*T(d))))*np.minimum(1,T(d)/.2)*np.minimum(1,(d-T(d))/.2),e1,e2,.12);martelo(e1,e2,.34,.14)
cama(mar,e2,e6,.25);add(F,boom(1.2),e2+.2,.4);add(F,boom(1.2),e3+.2,.4);add(F,ping(57),e5+.4,.13);add(F,ping(74),e6+.2,.13);add(F,swish(.9,200,1500),e6+1.2,.35);tac(at('e fechado',5)+.6,.5);bum(e8,.7);add(F,ping(69),e8+.1,.14)
q=at('com tinta',5)+1.3;cama(lambda d:filt(noise(int(d*SR)),900,5000)*(.55+.45*np.sin(2*np.pi*1.7*T(d)))*np.minimum(1,T(d)/.3)*np.minimum(1,(d-T(d))/.3),e9,q,.16);[tac(e10+.5+i*.17,.32) for i in range(12)];[add(F,metal(),e11+i*.17,.16,(i-2.5)/4) or add(F,boom(.8),e11+i*.17,.25) for i in range(6)];cama(guin,e11+.5,e12,.8)
bum(e12+.75,.8);add(F,agua(2.6,90,3000,.15),e12+.75,1);cama(mar,e13,ini(6),.4);cama(guin,e13,ini(6),.6);apito(e13+1.2,.12)
# 6
z=ini(6);f1=at('Para pegar',6);f2=at('ele enchia',6);f4=at('e entrava',6);f5=at('Aí jogava',6);f6=at('subia',6);f7=at('É como',6);f8=at('Cinco rebocadores',6);f9=at('E a entrega',6);f10=at('Em cada pilar',6);f11=at('Cada um',6);f12=at('Eles subiam',6);f13=at('Foram mais',6);f15=at('Um lado',6);f16=at('Depois o',6);f17=at('E no meio',6)
cama(mar,z,f7,.28);cama(guin,z,f2,.5);cama(gorg,f2,f4,.5);cama(lambda d:agua(d,100,1200),f2,f4,.5);cama(guin,f4-.3,f5,.6);cama(lambda d:agua(d,250,3200),f5,f6+1.4,.7);cama(guin,f5,f7,.6);bum(f6+.7,.6);add(F,sob(1.4),f6,.13)
cama(lambda d:agua(d,200,1300),f7,f8,.25);pingos(f7+1.2,f8,26);cama(mar,f8,f10,.4);cama(guin,f8,f10,.8);apito(f8+.4,.12);add(F,ping(57),f9+.4,.12);cama(vent,f10,f13,.2)
def garra(x): add(F,metal(),x,.2);tac(x,.5)
def pux(x,d=.42): add(F,filt(noise(int(d*SR)),60,420)*np.sin(np.pi*T(d)/d)[:int(d*SR)],x,.7)
N0=(f12-f10)*.42
for k in range(0,16):
    x=f10+k/.42
    if x<f12: garra(x);pux(x+.05,.9);garra(x+.42/.42)
for k in range(1,9):
    x=f12+(k+3-N0) if k+3-N0>=0 else 0
    if f12<x<f13: garra(x);pux(x+.03);garra(x+.42)
cama(guin,f13,f15,1);martelo(f13,f15,.45,.12);t=T(f15-f13);add(F,filt(noise(len(t)),40,200)*(t/t[-1]),f13,.6);add(F,hit(),f15-.3,.7);bum(f15+.1,.5);cama(guin,f16-.2,f17,.7);bum(f17-.2,.5);cama(vent,f15,ini(7),.22);add(F,sob(1.1),at('um buraco',6),.14)
# 7
z=ini(7);g2=at('Lá em cima',7);g3=at('Numa noite',7);g4=at('Quatro metros',7);g5=at('Pingando',7);g6=at('Agora três',7);g7=at('E as pontas',7);g8=at('Era esperado',7);g9=at('Ele subiu',7);g10=at('E a última',7);g11=at('De dia',7);g12=at('Quando chegou',7);g13=at('Fecharam',7);g14=at('Em março',7);g15=at('Era a maior',7)
cama(mar,z,g2,.4);cama(guin,z,g2,.6);cama(vent,g2,g3,.5);[add(F,metal(),g2+.6+i*1.3,.09) for i in range(3)];cama(mar,g3,g9,.18);cama(guin,g3,g5,1.1);[garra(g3+.6+i*.7) for i in range(int((g5-g3-.6)/.7))];q=at('Quatro metros',7);bum(q+1.0,.7);add(F,agua(g5-q,150,3200,.3),q+.6,.9);pingos(g5-1,g6,110,.16)
t=T(g8-g7+.6);add(F,filt(noise(len(t)),50,300)*(.6+.4*np.sin(2*np.pi*5*t))*np.sin(np.pi*t/t[-1])**.7,g7-.3,.8);[add(F,metal(),g7+x,.14) for x in(.2,.7,1.3)];add(F,hit(),at('três mil e',7),.6);cama(guin,g8,g9,.4);add(F,ping(69),at('ficar reta',7),.13)
n=44;d=(g11-.3-g9)/n;[tac(g9+i*d,.3) for i in range(n)];cama(guin,g9,g11,1);t=T(g11-g9);add(F,filt(noise(len(t)),60,300)*(t/t[-1])**1.2,g9,.5)
cama(vent,g11,g12,.3);add(F,filt(noise(int(1.2*SR)),300,1400)*np.sin(np.pi*T(1.2)/1.2)[:int(1.2*SR)],at('esticava',7)-.5,.4);cama(vent,g12,g13,.25);add(F,sob(1.1),at('uma fresta',7),.14);cama(guin,g13,g14,1.2);t=T(2.8);add(F,filt(noise(len(t)),40,260)*(t/t[-1])**2,g13+.3,1);bum(g13+3.1,.9);garra(g13+3.05)
cama(vent,g14,ini(8),.22);[add(F,swish(.9,200,1500),x,.3,(-1)**i*.6) for i,x in enumerate(np.arange(g14+.5,ini(8)-1,.8))];[add(F,ping(65+x),g14+.3+i*.22,.13) for i,x in enumerate((0,4,7))];apito(g15+.4,.12);add(F,hit(),g15+.3,.6)
# 8
z=ini(8);h1=at('O vento',8);h2=at('Ele se',8);h3=at('Cada um',8);h4=at('Mas eles',8);h5=at('É como',8);h6=at('Bastava',8);h7=at('O jeito',8);h8=at('Isso durou',8);h9=at('A solução',8);h10=at('na barriga',8);h11=at('trinta e duas',8);h12=at('Quando a ponte',8);h13=at('Elas puxam',8);h14=at('A ponte tenta',8);z9=ini(9)
def ond(d,f,lo=60,hi=420): t=T(d);return filt(noise(len(t)),lo,hi)*(.5+.5*np.sin(2*np.pi*f*t))**1.5*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
cama(lambda d:ond(d,.54),z,h1,1.0);cama(vent,z,h5,.55);P_=1/.62/2
for i in range(int((h5-h2)/P_)): add(F,swish(.75,250,1700),h2+i*P_,.34,(-1)**i*.5)
cama(lambda d:ond(d,.62),h4,h5,1.1);t=np.arange(h5,h6,np.pi/2.1);[add(F,swish(1.2,150,900),x,.25+.35*(x-h5)/(h6-h5),(-1)**i*.5) for i,x in enumerate(t)];[add(F,metal(),x,.05) for x in t]
cama(vent,h6,h8,1.0);cama(lambda d:ond(d,.54),h6,h8,1.2);[add(F,metal(),h6+i*.93,.1) for i in range(int((h7-h6)/.93))];add(F,hit(),at('cinquenta e cinco',8),.6);bum(h7+.2,.5);tique(h8+.2,at('dois mil',8)+.4,30,.32);add(F,ping(74),at('dois mil',8)+.4,.14);cama(vent,h9,h10,.25);add(F,swish(1,150,1100),h10-.2,.5)
[add(F,boom(.7),h11-.4+i*2.2/32,.16,(i%8-3.5)/5) or add(F,metal(),h11-.4+i*2.2/32,.05) for i in range(32)];cama(lambda d:ond(d,2.4/6.283),h12,h13,1.0);cama(lambda d:ond(d,3.1/6.283),h13,h14+1.6,1.0);cama(vent,h12,h14+1,.25);add(F,ping(69),h14+2.3,.15)
# 9
t=T(3.4)
for x in(B[9]+.1,at('Um dos',9),at('Outros falam',9),at('Oito pessoas',9)): add(F,(np.sin(2*np.pi*hz(50)*t)+.5*np.sin(2*np.pi*hz(57)*t))*np.exp(-t*1.0)*np.minimum(1,t/.01),x,.22)
i5=at('O teste',9);cama(mar,i5,at('Oito pessoas',9),.18)
# 10
z=ini(10);j1=at('Quase',10);j3=at('e lá embaixo',10);j4=at('Naquele',10);j5=at('Em cima',10);q1=at('carregou a',10);q2=at('e foi pescado',10);j6=at('O barco',10);j7=at('Você já',10)
cama(vent,z,j3,.3);[add(F,swish(.9,200,1500),x,.35,(-1)**i*.6) for i,x in enumerate(np.arange(z+.3,j1,.6))];cama(guin,j1,j3,.7);[tac(j1+i*.62,.12) or tac(j1+.09+i*.62,.12) for i in range(int((j3-j1)/.62))];cama(mar,j3,j5,.35);apito(j3+.4,.14);jato(j4,5);add(F,hit(),at('doze metros',10),.6);cama(mar,j5,q2,.4);add(F,swish(.8,200,1400),j5-.2,.4);add(F,swish(.8,200,1400),q1-.2,.4);bum(q2,.6);cama(guin,q2,j6,.9);pingos(q2,j6,40);cama(vent,j6,TOT-.3,.25);cama(mar,j6,TOT-.3,.2);cama(lambda d:ond(d,.54),j7,TOT-.6,.7);add(F,sob(1.6),j7+.1,.15)
M=M[:N];F=F[:N];tt=np.arange(N,dtype=np.float32)/SR
env=np.interp(tt,[0,.4,c11,c12-.05,c12+.15,c13+4.4,c14+.2,g8,B[9]-1.1,B[9]-.3,TOT-2.2,TOT],[.3,1,1,.12,0,0,.6,1,1,.75,1,0]);
M*=env[:,None];F*=np.interp(tt,[0,.2,X+.5,X+1.2,c14,c14+.5,TOT-1.2,TOT],[0,1,1,.7,.7,1,1,0])[:,None]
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
for p in range(1,11):
    a=int(B[p]*SR);z=int((B[p]+TT['dur'][p-1])*SR);print(p,'voz-fundo dB',round(20*np.log10(r(v[a:z]*.16)/r(bg[a:z])),1),'pico fundo 1s',round(20*np.log10(.16*r(v[a:z])/max(r(bg[i:i+SR]) for i in range(a,z,SR))),1))
