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
P={1:([Dm,Bb,Fa,Do],.5,1,1,1250),2:([Fa,Dm,Bb,Do],.0,1,.9,1300),3:([Dm,Fa,Do,Gm],1,1,1,1350),4:([Dm,Gm,Bb,A7],.7,.8,1,1000),5:([Dm,Bb,Gm,A7],1,1,1,1250),6:([Bb,Fa,Do,Dm],.0,1.1,1,1400),7:([Fa,Do,Dm,Bb],.9,1.1,1,1500),8:([Dm,Gm,Bb,A7],.5,.7,1,950),9:([Dm,Bb,Gm,A7],1.05,1,1.1,1200),10:([Dm,Bb,Fa,Do],.0,.8,.8,900),11:([Bb,Fa,Do,Dm],.8,1.1,1.05,1500)}
BT=60/92;BAR=4*BT
for p in range(1,12):
    a=B[p]-(.5 if p>1 else 0);z=(B[p+1]-.5) if p<11 else TOT;ch,bt,ar,g,br=P[p];n=max(1,round((z-a)/BAR/2));bar=(z-a)/n   # 2 compassos por acorde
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
# 1
a2=at('passava um',1);a3=at('Alguém tirou',1);a4=at('Fizeram isso',1);a5=at('ele voltou',1);z=ini(2)
cama(motor,0,a3,.85);rocks(0,a2,26,.25);add(F,swish(1.6,150,1200),a2-.3,.7);cama(lambda d:agua(d,120,900),a2,a3,.3);add(F,hit(),at('Não é seca',1)-.1,.7)
cama(agua,a3,a5,.22);add(F,swish(1.4,120,900),a3,.7);q=at('E quando',1);[add(F,hit(),a4+.6+i*(q-a4-.6)/6,.4,(-1)**i*.3) for i in range(6)];add(F,ping(62),q,.12)
bum(a5,.6);add(F,agua(z-a5+.4,90,2600,.3),a5-.1,.8)
# 2
b1=at('Uma barragem',2);b3=at('Só que o',2);b4=at('São quase',2);b6=at('Não dá para',2);b7=at('Sobra uma',2);q=at('ele precisa',2)
cama(lambda d:agua(d,180,1300),z,b3,.22);add(F,sob(1.3),b1+.2,.13);add(F,hit(),at('rocha firme',2),.7);cama(lambda d:agua(d,150,2600),b3,b4,.5)
for s_ in range(6):
    t=b4-.45+s_+.5
    if t<b6: add(F,boom(1.1),t,.4);add(F,agua(.7,300,2600,.1),t,.35);[tac(t+k*.11,.14) for k in range(4)]
cama(lambda d:agua(d,180,1400),b6,ini(3),.25);[add(F,ping(57),at('Não dá para',2),.13)];add(F,sob(q+1.2-b7),b7+.2,.15);add(F,ping(74),q+1.1,.13)
# 3
c1=at('Dois quilômetros',3);c2=at('Cento e cinquenta',3);c3=at('E noventa',3);c4=at('Um prédio',3);c5=at('Foram cinquenta',3);c6=at('Se cada',3);c7=at('Mas tinha',3);c9=at('Eles fecharam',3);c10=at('Um arco',3);c11=at('É por isso',3);c12=at('E no meio',3);c13=at('Cada uma',3);c14=at('Guarde',3)
a=ini(3);cama(motor,a,c2,.6);rocks(a+.6,c2-a-1,26,.3);add(F,swish(2.4,80,700),a+.8,.6);[add(F,hit(),x+.2,.5) for x in(c1,c2,c3)]
cama(motor,c2,c7,.75);add(F,swish(1.8,60,600),c3+.1,.8);rocks(c3+.2,1.6,22,.4);add(F,sob(1),c4-.4,.12);add(F,boom(1.6),c4+.65,.6)
add(F,hit(),at('cinquenta e cinco',3),.7);tique(c6+.4,at('milhões de viagens',3)+.4,34,.32);[add(F,metal(),c5+i*1.1,.08,(-1)**i*.4) for i in range(int((c7-c5)/1.1))]
add(F,ping(57),c7,.13);cama(lambda d:agua(d,180,1200),c7,c10,.26);q=at('com paredes',3);[add(F,boom(1.1),x,.35) for x in(c9+.5,q)];q=at('mais a água',3);add(F,agua(c11-q+.6,90,1500,.4),q-.3,.55);[add(F,hit(),q+i*.5,.4) for i in range(int((c11-q)/.5))];add(F,ping(69),at('mais firme',3),.14)
add(F,swish(.8,300,1800),c11-.2,.5);[add(F,filt(noise(int(.1*SR)),900,4000)*np.exp(-T(.1)*30),c11+.6+i*.42,.16) for i in range(int((c12-c11-.6)/.42))]
[tac(c12+.5+i*.125,.3) for i in range(12)];add(F,boom(1.3),c12+2,.4);cama(motor,c12,ini(4),.45);[add(F,metal(),c14+i*.9,.14) for i in range(int((ini(4)-c14)/.9))];add(F,ping(74),c14+.2,.14)
# 4
d1=at('O rio novo',4);d2=at('E elas estão',4);d3=at('Não dava',4);d4=at('Então os',4);d5=at('Começou no',4);d6=at('Um Dois Três',4);e1=at('Dois Três',4);e2=at('Três Em três segundos',4);d8=at('E o rio Paraná',4)
cama(lambda d:agua(d,150,1200),ini(4),d2,.28);add(F,hit(),d2-.2,.6);[tac(d2+i*2/20,.3) for i in range(20)];add(F,hit(),at('cinquenta e oito',4),.9)
cama(motor,d3,d4,1);cama(lambda d:agua(d,60,500),d3,d4,.6);add(F,metal(),d4,.1);n=int((d6-.3-d4)*9);[add(F,ping(84),d4+i/9,.035,((i%14)/7-1)*.6) for i in range(n)]
[add(F,hit(),x,1.1) or add(F,TK,x,.9) for x in(d6,e1,e2)];t=T(e2-d6);add(F,filt(noise(len(t)),60,300)*(t/t[-1])**2,d6,1.0)
X=e2+.15;bum(X,1.5)
for i in range(16): add(F,boom(1.7),X+.04+i*2.2/16,.75-.02*i,(-1)**i*i/18)
rocks(X+.5,3.4,90,.6);add(F,agua(ini(5)-X-.7,70,3000,1),X+.7,1.0);add(F,swish(2,80,900),d8-.2,.7)
# 5
f2=at('Para secar',5);f3=at('Jogando pedra',5);f4=at('E aqui vem',5);f6=at('Com o rio é',5);f7=at('E mais fácil',5);f8=at('Um dos engenheiros',5);f9=at('E que tiveram',5);f10=at('Foram duas',5);f11=at('E o rio velho',5);z=ini(6)
cama(lambda d:agua(d,180,1400),ini(5),f2,.25);[add(F,ping(65+i*5),at('dois caminhos',5)-.1+i*.45,.12) for i in range(2)];cama(motor,f2,f4,.6);cama(lambda d:agua(d,150,1500),f2,f4,.3);rocks(f3-.2,f4-f3,40,.5);[add(F,boom(1),f3+i*.8,.3,(-1)**i*.4) for i in range(int((f4-f3)/.8))]
q=at('com o dedo',5);cama(lambda d:agua(d,700,3200),f4,q,.16);add(F,agua(f6-q,1800,8000,.12),q,.26)
cama(motor,f6,f8,.6);t=T(f8-f6);add(F,filt(noise(len(t)),150,2200)*(.35+.75*np.minimum(1,t/(f7-f6)))*np.minimum(1,(t[-1]-t)/.3),f6,.65);rocks(f6,f8-f6,44,.5);[add(F,boom(1),f7+i*.9,.35,(-1)**i*.4) for i in range(int((f8-f7)/.9))]
cama(lambda d:agua(d,120,1900),f8,f9,.45);add(F,hit(),at('oito mil',5),.8);cama(motor,f9,f11,.6);add(F,ping(69),at('passavam só',5),.14);rocks(f9,f10-f9,26,.45);bum(f10-.15,.45);[add(F,hit(),at(w,5),.6) for w in('uma antes','outra depois')]
cama(lambda d:gorg(d),f11,z,.14);add(F,swish(1.6,100,700),f11-.2,.5)
# 6
g1=at('A água foi',6);g2=at('E apareceu',6);g4=at('É aqui',6);g5=at('Anos depois',6);g6=at('Mas o rio',6);g7=at('O chão era',6);g8=at('E entre',6);g9=at('Pense numa',6);g10=at('ela escorrega',6);g11=at('Agora coloque',6);g12=at('E atrás',6);g13=at('A solução',6);g14=at('e encher',6);g15=at('Viraram',6)
cama(motor,z,g4,.6);cama(gorg,z+.5,g2+1,.45);cama(motor,g4,g6,.9);rocks(g4,g6-g4,40,.3);[add(F,hit(),g5+.4+i*.5,.35) for i in range(3)]
add(F,ping(57),g6,.13);cama(motor,g6,g7,.6);[add(F,agua(1.3,60,700,.3),g7+i*(g8-g7)/3.4,.7) or add(F,swish(1,1500,5000),g7+.9+i*(g8-g7)/3.4,.18) for i in range(3)];cama(motor,g8,g9,.3);add(F,hit(),at('a rocha era',6),.5)
add(F,swish(.6,300,1500),g9-.1,.4);add(F,filt(noise(int(.9*SR)),500,3000)*np.sin(np.pi*T(.9)/.9)[:int(.9*SR)],g10-.1,.3);tac(g10+.9,.4)
[add(F,boom(1),g11+i*.35,.35) for i in range(5)];add(F,agua(g13-g12,90,1500,.3),g12,.6);add(F,motor(g13-g12+.3),g12+.3,1);[add(F,metal(),g12+.5+i*.3,.07) for i in range(int((g13-g12)/.3))];add(F,hit(),at('cento e noventa',6),.7)
q=(g14-.2-g13-.6)/8;[add(F,drill(max(.2,q*.85)),g13+.6+i*q,.35,(i-3.5)/6) for i in range(8)];[add(F,hit(),g14+.12+i*1.3/8,.5,(i-3.5)/6) or tac(g14+.12+i*1.3/8,.3) for i in range(8)];cama(lambda d:agua(d,120,900),g15,ini(7),.25);add(F,boom(1.4),at('Para a barragem',6)-.1,.5)
# 7
z=ini(7);h2=at('Neles',7);h3=at('Num único',7);h4=at('É como',7);h5=at('No auge',7);h6=at('E nem todos',7);h7=at('foram cento',7);h8=at('Em quatro anos',7);h9=at('Faltava devolver',7)
cama(motor,z,h5,.6);[add(F,metal(),z+.5+i*.62,.09,(-1)**i*.5) for i in range(int((h5-z)/.62))];add(F,swish(1.8,300,1600),at('Sete cabos',7),.4);add(F,agua(1.4,120,900,.2),at('oito metros',7),.5);tique(h3+.5,at('sete mil',7)+.7,36,.34);add(F,hit(),at('sete mil',7)+.7,.8);[add(F,boom(1),h3+i*.55,.28,(-1)**i*.4) for i in range(int((h5-h3)/.55))];add(F,ping(74),h4+.4,.13)
t=T(h6-h5+.4);add(F,filt(noise(len(t)),220,900)*(.6+.4*np.sin(2*np.pi*3.4*t))*np.minimum(1,t/.8)*np.minimum(1,(t[-1]-t)/.8),h5,.45);[tac(h5+i*.09+rng.random()*.05,.1) for i in range(int((h6-h5)/.09))]
t=T(3);add(F,(np.sin(2*np.pi*hz(50)*t)+.5*np.sin(2*np.pi*hz(57)*t))*np.exp(-t*1.1)*np.minimum(1,t/.01),h7,.3)
cama(motor,h8,h9,.6);[add(F,boom(1),h8+i*.3,.4,(-1)**i*.3) for i in range(11)];add(F,hit(),at('sessenta e cinco',7),.8);cama(lambda d:agua(d,150,1200),h9,ini(8),.3);add(F,sob(1.4),h9,.13)
# 8
z=ini(8);i2=at('Lembra das',8);i3=at('Elas começam',8);i4=at('Oito minutos',8);i5=at('E o rio Paraná',8);i6=at('Abaixo da',8);i7=at('Acima a',8);i8=at('O plano',8);i9=at('Só que o rio',8)
t=T(i6-z);k=np.interp(t+z,[z,z+.4,i3,i5,i6],[0,1,1,.12,0]);add(F,filt(noise(len(t)),110,2600)*k,z,.75);[add(F,TK,x,.5) for x in np.arange(at('Cinco e quarenta',8),i3,.5)];add(F,ping(62),i2,.13);cama(motor,i3,i5,.9);[add(F,metal(),i3+.3+i*(i5-i3-.3)/14,.13,(-1)**i*.5) for i in range(14)];[bum(i5-.7+i*.16,.4) for i in range(5)]
[add(F,drop(),i6+rng.random()*(i7-i6),.14,rng.random()-.5) for _ in range(18)];cama(gorg,i6,i7,.12);cama(gorg,i7,ini(9),.3);add(F,sob(1.4),at('Acima a',8)+.2,.12);tique(at('Noventa dias',8)-.2,at('Noventa dias',8)+.8,14,.3);trov(i9,.55)
# 9
z=ini(9);j1=at('E veio a',9);j2=at('A água subia',9);j4=at('E não existia',9);j5=at('e a próxima',9);j7=at('Dia dez',9);j8=at('Dia doze',9);j9=at('Dia catorze',9);j10=at('Na manhã',9);j11=at('Cem metros',9);j12=at('O que era',9);j13=at('E a barragem',9)
add(F,chuva(j11-z+1),z,.34);[trov(x,g) for x,g in((B[9]+.15,.7),(j1+1,.8),(j2+1.4,.4),(j4,.6),(j5+2.4,.45))];t=T(j11-z);add(F,filt(noise(len(t)),70,900)*(.3+.7*t/t[-1])*np.minimum(1,(t[-1]-t)/.5),z,.7);add(F,sob(1.5),at('sete metros',9),.14)
[bum(x,.7) for x in(j7,j8,j9)];[add(F,hit(),x+.2,.7) for x in(j7,j8,j9)];q=at('chegou',9) if 0 else j11;add(F,sob(1.3),j11,.15);add(F,hit(),j11+.9,.7);cama(lambda d:agua(d,150,1200),j11,ini(10),.25);add(F,swish(1.4,150,1000),j12,.5);[add(F,ping(65+x),j13+i*.3,.13) for i,x in enumerate((0,4,7))]
# 10
z=ini(10);k1=at('Ele cobriu',10);k3=at('Mais de trinta',10);k4=at('E Sete Quedas',10);k5=at('desapareceu',10);k6=at('Itaipu virou',10)
cama(lambda d:agua(d,150,900),z,k1+.45,.22);cama(lambda d:gorg(d),k1+.45,k3,.2);cama(lambda d:agua(d,50,240),k1+.45,k3,.4);cama(lambda d:agua(d,250,1800),k3,k4,.22);cama(motor,k3,k4,.25)
t=T(k6-k4+.3);k=np.interp(t+k4,[k4,k4+.3,k5-.3,k6-.5,k6+.3],[0,1,1,.08,0]);add(F,filt(noise(len(t)),120,3400)*k,k4,.75);add(F,ping(50),k5+.4,.2)
def luz(d): t=T(d);return (np.sin(2*np.pi*60*t)+.5*np.sin(2*np.pi*120*t)+.3*np.sin(2*np.pi*180*t))*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.4)
cama(luz,k6,ini(11),.12);cama(lambda d:agua(d,180,1400),k6,ini(11),.22);add(F,hit(),k6,.7)
# 11
z=ini(11);l2=at('Hoje a água',11);l3=at('E o fundo',11);l5=at('Tiraram um',11);l6=at('construíram na',11);l7=at('e devolveram',11);l9=at('Qual obra',11)
cama(lambda d:agua(d,180,1400),z,l2,.25);cama(gorg,l2,l3,.3);cama(luz,l2,l3,.1);cama(motor,l3,l3+2,.7);cama(lambda d:agua(d,70,1800),l3+.6,l5,.5);cama(gorg,l3+1,l5,.3)
add(F,swish(1.4,120,1000),l5-.1,.7);[add(F,hit(),l6-.1+i*.14,.4) for i in range(8)];bum(l7-.2,.5);add(F,agua(l9-l7,90,2400,.4),l7-.1,.6);u=l9;add(F,sob(1.8),u,.18);add(F,ping(77),u+.2,.12);cama(lambda d:agua(d,180,1300),u,TOT-.3,.25)
M=M[:N];F=F[:N];tt=np.arange(N,dtype=np.float32)/SR
h6=at('E nem todos',7);h8=at('Em quatro anos',7);k5=at('desapareceu',10);env=np.interp(tt,[0,.4,d6-.4,d6,X+.2,X+2.6,i5-.1,i5+.4,i7-.4,i7+.6,h6+999,TOT+999] if 0 else [0,.4,d6-.4,d6,X+1.4,X+3,h6-.2,h6+.6,h8-.4,h8+.2,i5-.1,i5+.4,i7-.4,i7+.6,j10-.2,j10+.5,j13,j13+.5,TOT-2.2,TOT],[.3,1,1,.15,.2,1,1,.35,.35,1,1,.35,.35,1,1,.5,.5,1,1,0])
M*=env[:,None];F*=np.interp(tt,[0,.2,X+.5,X+.9,d8,d8+.4,TOT-1.2,TOT],[0,1,1,.68,.68,1,1,0])[:,None]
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
for p in range(1,12):
    a=int(B[p]*SR);z=int((B[p]+TT['dur'][p-1])*SR);print(p,'voz-fundo dB',round(20*np.log10(r(v[a:z]*.16)/r(bg[a:z])),1),'pico fundo 1s',round(20*np.log10(.16*r(v[a:z])/max(r(bg[i:i+SR]) for i in range(a,z,SR))),1))
