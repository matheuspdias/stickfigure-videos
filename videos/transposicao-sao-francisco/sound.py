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
P={1:([Dm,Bb,Fa,Do],.5,1,1,1250),2:([Fa,Dm,Bb,Do],.0,1,.9,1300),3:([Dm,Fa,Do,Gm],1,1,1,1350),4:([Bb,Fa,Do,Dm],.0,1.15,1,1400),5:([Fa,Do,Dm,Bb],.7,1.1,1,1500),6:([Dm,Bb,Gm,A7],1,1,1,1250),7:([Dm,Gm,Bb,A7],.45,.7,1,900),8:([Bb,Do,Dm,Fa],.35,1,.9,1200),9:([Bb,Fa,Do,Dm],.8,1.1,1.05,1500)}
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

def agua(d,lo=250,hi=2400,a=.5): return band(d,lo,hi,a)
def gorg(d): t=T(d);return filt(noise(len(t)),200,1100)*(.55+.45*np.sin(2*np.pi*7*t+2*np.sin(2*np.pi*1.3*t)))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def sob(d=1.6): t=T(d);f=180+520*(t/d)**1.5;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**1.2
def tique(t0,t1,n,g=.28):
    for i in range(n): add(F,TK,t0+(t1-t0)*i/n,g)
def ini(n): return B[n]-.35
# 1
a=at('Mas no',1);add(F,agua(a+.6,120,2600,.25),0,.55);add(F,swish(1.2,120,900),a-.4,.7)
b=at('É como',1);c=at('E ele não',1);d=at('Para entender',1);add(F,motor(d-a),a,.45);add(F,gorg(b-a),a,.3);add(F,hit(),at('trezentos e',1),.7)
tique(b+.3,at('cento e dez',1),26,.3);add(F,hit(),at('cento e dez',1),.8);add(F,gorg(d-c+.3),c,.45)
q=at('cortar o',1);add(F,swish(2,150,1500),q-.2,.9);add(F,motor(1.6),q,.5)
# 2
a=at('Do outro lado',2);add(F,agua(a-ini(2),200,1500),ini(2),.22);q=at('quando chove',2);add(F,agua(2.6,900,6000,.6),q-1.1,.24);[add(F,drop(),q-1+rng.random()*2.3,.05,rng.random()-.5) for _ in range(40)]
q=at('É só abrir',2);add(F,sob(1.3),q,.16);q=at('O chão não',2);add(F,hit(),q,.8);add(F,swish(1.4,80,600),q,.6);q=at('E água nenhuma',2);add(F,agua(2.6,150,900),q,.25);add(F,ping(57),at('Já se',2),.14);add(F,hit(),at('Faltava',2)+.3,.7)
# 3
a=ini(3);b=at('O canal chega',3);add(F,gorg(b-a),a,.35);add(F,motor(b-a),a,.4);q=at('tem o tamanho',3);[add(F,hit(),q+.4+i*.35,.5) for i in range(3)]
c=at('tão largo',3);add(F,motor(c-b),b,.7);add(F,gorg(c-b),b,.25);add(F,sob(1.8),at('Ela joga',3)+.2,.14)
q=at('E a água sobe',3);[add(F,metal(),c+.25+i*.48,.07,(-1)**i*.3) for i in range(int((q-c-.2)/.48))]
d=at('São dois',3);add(F,gorg(d-q),q,.5);add(F,sob(1.6),q,.2);add(F,agua(1.8,250,2600),at('Lá em cima',3)+.3,.3);[add(F,swish(1.8,200,1200),d+x,.45,p) for x,p in((.4,-.4),(.9,.4))]
for i,w in enumerate(('O primeiro','O segundo','O terceiro')): add(F,sob(1.0),at(w,3)+.1,.14);add(F,ping(65+i*4),at(w,3)+.9,.13)
a=at('Nesse terceiro',3);b=at('É a força',3);c=at('No Eixo Leste',3);add(F,motor(b-a),a,1.05);add(F,hit(),at('mil cavalos',3)+.2,.8)
t=T(c-b);add(F,np.tanh(3*(np.sin(2*np.pi*(52*t+9*t*t/(c-b)))+.6*np.sin(2*np.pi*(79*t+14*t*t/(c-b)))))*filt(noise(len(t)),20,60)*np.minimum(1,t/.8)*np.minimum(1,(c-b-t)/.3),b,.9);add(F,motor(c-b),b,.8);add(F,agua(c-b-2,150,1200),b+2,.3)
q=at('E por que',3);[add(F,sob(.6),c+i*(q-c-1)/6,.12,(-1)**i*.3) for i in range(6)];add(F,gorg(q-c),c,.3);add(F,hit(),at('Somando',3)+.1,.8)
a=at('Uma coluna',3);z=at('trezentas toneladas',3);add(F,gorg(z-q),q,.3);[tac(z-.6+(i/30)*2.2,.3) for i in range(30)];add(F,hit(),z+1.7,1);q=at('Dividindo',3);[add(F,swish(.6,200,900),q+i*.2,.35) or add(F,metal(),q+.5+i*.2,.1) for i in range(6)]
a=at('Mesmo assim',3);z=ini(4);k=0
while a-.35+k+.45<z: add(F,boom(1.4),a-.35+k+.45,.42);add(F,agua(.5,300,2500,.1),a-.35+k+.47,.25);k+=1
# 4
a=ini(4);b=at('Só que essa',4);c=at('E tem que',4);add(F,agua(c-a,220,1400),a,.22);add(F,sob(1.8),b+.4,.1);q=at('dez centímetros a',4);add(F,TK,q-.1,.8);add(F,ping(76),at('Dez centímetros É',4),.14)
q=at('Se o canal',4);d=at('E teria',4);e=at('Por isso',4);add(F,swish(1.8,80,700),q,.8);add(F,agua(e-q,200,3200),q+.3,.45);add(F,hit(),d,.6);add(F,motor(e-d),d,.6)
z=at('O canal também',4);add(F,agua(z-e,220,1300),e,.22);[add(F,filt(noise(int(.08*SR)),150,1200)*np.linspace(1,0,int(.08*SR))**2,e+i*.6,.28,(-1)**i*.2) for i in range(int((z-e)/.6))]
q=at('primeiro vai',4);add(F,swish(1.2,300,2600),q,.7);add(F,hit(),q+1,.4);q=at('Por cima dela',4);add(F,swish(1.1,80,500),q,.6);add(F,boom(1.4),q+1,.4)
add(F,sob(.6),at('vinte e cinco metros',4),.12);add(F,sob(.5),at('e cinco de',4),.12);q=at('Cabe um',4);add(F,boom(1.6),q+.6,.55);rocks(q+.6,.6,8,.2)
q=at('E a obra',4);add(F,gorg(2.2),q,.3);tique(q+.4,at('sete quilômetros',4)+.3,24);add(F,hit(),at('sete quilômetros',4)+.3,.6);q=at('Mais do que',4);add(F,swish(1.8,150,1200),q,.6);add(F,motor(2.4),q,.4)
# 5
a=ini(5);b=at('Às vezes o',5);c=at('Então a obra',5);add(F,agua(b-a,220,1400),a,.22);add(F,agua(c-b,300,3400,.4),b,.34);add(F,swish(2,60,500),b,.4)
d=at('Uma ponte',5);add(F,agua(d-c,220,1200),c,.18);q=at('Passa o rio',5);n=12;[add(F,hit(),d-.1+i*(q-d)/n,.35,(-1)**i*.3) or add(F,metal(),d+i*(q-d)/n,.05) for i in range(n)];z=ini(6);add(F,agua(z-q,220,2200),q,.4);add(F,hit(),q,.6);q=at('São treze',5);tique(q,q+1.2,13,.4)
# 6
q=at('Na divisa',6);add(F,ping(62),q+.5,.12);add(F,sob(1.2),at('Dava para dar',6),.13);add(F,sob(1.2),at('Dava para subir',6),.16);[add(F,hit(),at(w,6)+1.15,.5) for w in('Dava para dar','Dava para subir')];q=at('Decidiram',6);add(F,swish(1.8,120,1500),q,.9);add(F,motor(1.8),q,.5)
q=at('O túnel se',6);add(F,motor(2),q,.5);add(F,hit(),at('quinze',6),.7);z=at('Se você viu',6);add(F,gorg(z-q-1.8),q+1.8,.3);b=at('Não foi com',6);add(F,train(max(1.5,b-z)),z,.7);e=at('Foi com explosivo',6);add(F,motor(e-b),b,.7);add(F,hit(),b+.1,1);bum(at('explosivo',6),.65)
a=at('Fura a',6);c=at('carrega detona',6);add(F,drill(c-a),a,.42);q=at('detona',6);[tac(c+i*(q-c)/6,.2) for i in range(6)];bum(q,.55);rocks(q+.3,1.2,20,.4);w=at('Cada volta',6);add(F,motor(w-q+.6),q+.5,.6)
q=at('doze a',6);tique(q-.4,q+1.4,10,.4);q=at('setecentos',6);[tac(q-.8+i*.11,.14) for i in range(18)];bum(at('E avançava',6)+.35,.55)
a=at('Faz a',6);z=at('Para não levar',6)-.5;[add(F,boom(1),a+.1+(z-a-.1)*i/11,.24,(-1)**i*.4) for i in range(11)];tique(a+.1,z,40,.2);add(F,hit(),z,.7)
q=at('atacaram',6);w=at('Hoje a',6);[add(F,boom(1.1),q-.2+i*(w-q)/14,.26,(i%6-2.5)/4) for i in range(14)];z=ini(7);add(F,agua(z-w,160,1100,.8),w,.42);[add(F,drop(),w+rng.random()*(z-w),.07,rng.random()-.5) for _ in range(18)]
# 7
a=ini(7);b=at('Em junho',7);add(F,agua(b-a,60,300,1),a,.5);add(F,hit(),at('E uma vez',7),.6);q=at('Menos de',7);add(F,gorg(q-b),b,.3);g=at('abriram',7);add(F,motor(1.2),g,.6);v=at('uma válvula',7);add(F,agua(v-g+.6,200,1800),g+.4,.45);add(F,hit(),v+.9,1.1);add(F,metal(),v+.92,.3);im=at('Imagine',7);add(F,agua(max(1,im-v-.9),60,350,.2),v+1,.4)
p=at('uma porta',7)+.75;add(F,train(p-im+.4),im,.9);add(F,boom(2),p,.85);add(F,metal(),p,.4);[add(F,hit(),p+.3+i*.3,.6-.12*i,(-1)**i*.4) for i in range(4)];add(F,ping(57),at('golpe',7),.16)
a=at('É o mesmo',7);q=at('fecha a',7)+.35;add(F,agua(q-a,900,6500,.15),a,.32);add(F,hit(),q,1);[add(F,metal(),q+i*.09,.22*.8**i) for i in range(9)];r=at('Rompeu',7);a=at('Só que ali',7);add(F,motor(r-a),a,.9);[add(F,hit(),a+i*.4,.4+.05*i) for i in range(int((r-a)/.4))]
z=at('Cerca de',7);bum(r,.8);add(F,agua(z-r+.6,150,4200,.12),r,.55);rocks(r+.8,z-r-.8,30,.35);q=at('A primeira',7);tique(z+1.2,q,22,.18);add(F,agua(q-z,100,700),z,.15);e=at('A perícia',7);add(F,agua(2.4,150,3600,.4),q,.4);add(F,hit(),at('E a barragem',7)+.4,.5)
k=at('Mas aquele',7);[add(F,metal(),e+.7+i*1.43,.12) for i in range(int((k-e)/1.43))];add(F,gorg(ini(8)-k),k,.3);q=at('Quando a',7);[add(F,ping(65+4*i),q+.75+i*.35,.13) for i in range(3)]
# 8
a=ini(8);b=at('E essa conta',8);t=T(b-a);add(F,(np.sin(2*np.pi*60*t)+.5*np.sin(2*np.pi*120*t)+.3*np.sin(2*np.pi*180*t))*np.minimum(1,t/.5)*np.minimum(1,(b-a-t)/.4),a,.13);q=at('milhões',8);tique(at('Em dois mil e vinte e seis',8)+1,q+.3,40,.3);add(F,hit(),q+.3,.7)
add(F,metal(),b+.7,.18);add(F,swish(1,300,2000),b+.7,.5);[add(F,metal(),at(w,8)+.2,.12) for w in('Quem defende','Quem critica')]
a=at('Em abril',8);z=at('Quem critica',8);add(F,agua(z-a,250,2800),a,.42);tique(a,at('Em agosto',8)+1.6,22,.2);add(F,ping(77),at('Em agosto',8)+1.6,.15)
a=at('que muita',8);b=at('E faz uma',8);add(F,swish(b-a,1200,6000),a,.2);c=at('Mas chega',8);add(F,agua(c-b,220,1600),b,.25);d=at('Nem sempre',8)+.8;[add(F,drop(),c+.4+i*1.0,.4) for i in range(int((d-c)/1))]
[add(F,hit(),at(w,8),.5) for w in('adutoras','tratamento','canos')];a=at('Em alguns',8);b=at('Quanto ao',8);add(F,agua(b-a,220,1400),a,.2);add(F,swish(b-a,300,900),a,.2);c=at('tão cheia',8);add(F,gorg(c-b),b,.3);add(F,agua(ini(9)-c-.4,120,2800,.8),c+.4,.7)
# 9
a=ini(9);[add(F,ping(65+x),at(w,9)+.8,.13) for x,w in((0,'A água chegou'),(4,'Ao Ceará'),(7,'Ao Rio Grande'))];q=at('E ela ainda',9);add(F,gorg(q-a),a,.3);b=at('Bombas novas',9);[add(F,boom(1.3),b+.35+i*.5,.45) or add(F,metal(),b+.37+i*.5,.12) for i in range(3)]
c=at('Então quando',9);s=at('Se as',9);add(F,motor(s+.6-q),q,.7);add(F,gorg(s-c+.6),c,.4);t=T(2.2);add(F,np.sin(2*np.pi*np.cumsum(90*np.exp(-t*1.1))/SR)*np.exp(-t*.9),s+.5,.8);add(F,agua(2.4,100,1200,.5),s+.8,.35);u=at('Qual obra',9);add(F,motor(TOT-u),u,.5);add(F,sob(1.8),u,.2);add(F,gorg(TOT-u-.3),u+.4,.4);add(F,ping(77),u+.2,.12)
M=M[:N];F=F[:N];tt=np.arange(N,dtype=np.float32)/SR
r1=at('Rompeu',7);s9=at('Se as',9);q9=at('Qual obra',9);env=np.interp(tt,[0,.4,r1-1.2,r1-.1,r1+1.5,r1+3,s9+.3,s9+1,q9-.3,q9+.4,TOT-2.2,TOT],[.3,1,1,.25,.35,1,1,.3,.35,1,1,0])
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
