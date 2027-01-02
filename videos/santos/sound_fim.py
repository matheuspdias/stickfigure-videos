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
P={1:([Dm,Bb,Gm,A7],.8,1,1.05,1250),2:([Fa,Dm,Bb,Do],.9,1,.95,1350),3:([Fa,Do,Dm,Bb],.6,1,.95,1250),4:([Dm,Fa,Do,Gm],1,1,1,1300),5:([Bb,Fa,Do,Dm],.7,1.1,1,1400),6:([Dm,Bb,Gm,A7],1,1,1,1250),7:([Dm,Gm,Bb,A7],.9,1.05,1.05,1300),8:([Dm,Bb,Fa,Do],.95,1.1,1,1450),9:([Dm,Gm,Bb,A7],1,1.1,1.05,1300),10:([Bb,Fa,Do,Dm],.7,1.1,1.05,1500)}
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

fac=lambda d:fund(d)
def press(d): t=T(d);return (.5*np.sin(2*np.pi*(70+5*np.sin(2*np.pi*.7*t))*t)*.25+filt(noise(len(t)),90,520)*.9*(.7+.3*np.sin(2*np.pi*3*t)))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def gem(t0,g=.3,d=1.6): k=T(d);f=92+16*np.sin(2*np.pi*.9*k)+7*np.sin(2*np.pi*5*k);add(F,filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5,120,900)*np.sin(np.pi*k/d)**1.4,t0,g)
def crk(t0,g=.5):
    for x in(0,.07,.16,.3,.38): add(F,filt(noise(int(.09*SR)),600,6500)*np.exp(-T(.09)*55),t0+x,g*(1-x),rng.random()-.5)
def sw(t,g=.35): add(F,swish(.9,200,1500),t-.35,g,(-1)**int(t)*.3)
# 1
cama(press,0,6,.7);gem(.3,.3,2);bum(.15,.7);sw(6);cama(vent,6,8.7,.2);cama(press,8.7,15.6,.9);[tac(10.8+i*.5,.22) for i in range(9)];sw(15.6);gem(16,.35);bum(17.6,.5);sw(18.9);[add(F,boom(.8),19.2+i*.3,.3) for i in range(6)];bum(21.1,.7);cama(press,22.9,26.3,.7);crk(26.3);crk(27,.4);sw(27.9);cama(mar,27.9,32.4,.35);add(F,swish(2.6,60,600),32.4,.7);cama(fund,33,35.6,.6)
# 2
[add(F,drill(.48),36+i*.5,.45) for i in range(15)];cama(guin,35.8,43.6,.8);rocks(36,7,25,.3);add(F,ping(69),40.4,.12);cama(mar,45.9,52.6,.3);[add(F,boom(.9),46.5+i*.36,.3,(i%5-2)/4) for i in range(15)];sw(52.6);tac(53.2,.5);add(F,ping(69),53.2,.12);sw(57.3);add(F,ping(74),59.9,.12);add(F,swish(2,60,600),62.2,.6);cama(fund,63,78.5,.55);cama(gorg,67,76,.14);[add(F,hit(),x,.5) for x in(67.2,74.4,76.6)];bum(79.5,.6)
# 3
add(F,swish(.8,300,2000),81.5,.3);tac(84.1,.3);cama(lambda d:agua(d,300,2600),85.8,91,.28);pingos(85.6,91.2,70,.16);sw(91.3);gem(94.2,.3,2.4);cama(fund,92.5,101.8,.5);cama(gorg,92.5,101.5,.12);add(F,ping(69),98.5,.12);add(F,ping(62),100.55,.13);[add(F,boom(.9),102+i*.9,.35) for i in range(4)];martelo(102,107,.55,.1);crk(107.9,.9);bum(108.1,.9);rocks(108.1,1.4,24,.4);tac(111,.4);add(F,swish(1.6,70,700),114,.5);bum(116.1,.6);cama(fund,114.5,ini(4),.5);gem(120,.25,3);gem(126.8,.35,1.8)
# 4
bum(130.4,.4);cama(fund,130,146,.5);add(F,boom(1.3),134.1,.5);add(F,swish(1.4,70,700),136.5,.4);add(F,hit(),138.6,.6);gem(141.8,.35,2);gem(143.9,.4,2);sw(146);add(F,sob(.9),146.4,.14);add(F,filt(noise(int(.7*SR)),80,500)*np.sin(np.pi*T(.7)/.7)[:int(.7*SR)],146.7,.5);sw(149.1);cama(mar,149,163.2,.3);bum(153.9,.5);add(F,ping(69),158.9,.12);gem(161.3,.3);sw(163.3);cama(vent,163.3,167.2,.2)
# 5
gem(167.6,.2);[add(F,swish(1.1,150,900),169.7+i*1.2,.3,(-1)**i*.6) for i in range(4)];add(F,filt(noise(int(1.5*SR)),250,1600)*np.sin(np.pi*T(1.5)/1.5)[:int(1.5*SR)],174.5,.4);tac(176,.6);add(F,filt(noise(int(.9*SR)),200,1200)*T(.9)[:int(.9*SR)],176.7,.3);tac(177.65,.3);[tac(177.8+i*.25,.35) for i in range(3)];cama(gorg,180,184,.35);cama(mar,186.1,190.7,.3);sw(190.8);gem(193.6,.35);bum(194.6,.5);[tac(197.2+i*.12,.35) for i in range(5)];bum(197.5,.6);cama(mar,198.4,205.5,.3);sw(205.5);add(F,ping(69),207,.13)
# 6
cama(vent,209.5,219,.2);add(F,ping(69),212.4,.12);gem(215,.3,3);tique(216,218.6,8,.3);sw(219.2);[add(F,hit(),222+i*.42,.5) or add(F,metal(),222+i*.42,.12) for i in range(15)];cama(fund,223.5,229.3,.5);bum(229.8,.6);gem(230,.3);add(F,swish(1.4,150,1200),232.3,.3);add(F,ping(69),234,.13);sw(239.3);add(F,swish(1.8,200,1400),239.5,.35);bum(240.9,.5);sw(242.3);gem(242.6,.25);add(F,ping(72),244,.14);sw(246.2);add(F,ping(65),246.9,.12);cama(press,253.6,256.2,.8);bum(254,.5)
# 7
add(F,swish(1.2,100,900),257.6,.5);bum(260.9,.7);cama(guin,261.9,278,.9);[add(F,drill(.48),264.3+i*.5,.42,(-1)**i*.3) for i in range(27)];rocks(264.5,13,40,.3);cama(fund,268,290,.5);[add(F,hit(),x,.45) for x in(268.9,271.2,273.5,277.6)];cama(gorg,278.3,285.2,.35);[add(F,sob(1),282+i*1.1,.08) for i in range(3)];cama(lambda d:agua(d,90,800),285.3,290,.5);cama(gorg,285.3,290,.25);bum(290.2,.5);[tac(293.4+i*.5,.25) for i in range(9)]
# 8
cama(guin,298,305.6,.7);[add(F,boom(1),300.7+i*.4,.45,(i-3)/5) or tac(300.9+i*.4,.3) for i in range(7)];add(F,ping(69),306.6,.12);[add(F,metal(),312.35+i*.155,.15,(-1)**i*.4) or tac(312.35+i*.155,.3) for i in range(14)];cama(press,314.9,319.1,.9);add(F,hit(),317.6,.6);[add(F,metal(),319.4+i*.11,.07,(i%7-3)/5) or add(F,TK,319.4+i*.11,.3) for i in range(30)];bum(322.9,.7);cama(press,322.3,324,.8);cama(press,324.1,333.4,.6);gem(326.4,.3,2);[tac(324.4+i*.6,.2) for i in range(14)];bum(333.3,.4);cama(lambda d:filt(noise(int(d*SR)),1800,7000)*(.5+.5*np.sign(np.sin(2*np.pi*13*T(d))))*np.minimum(1,T(d)/.2)*np.minimum(1,(d-T(d))/.1),333.6,334.8,.28);bum(334.85,1);rocks(334.9,1.2,18,.4);gem(335.2,.4,2.4);cama(vent,338.4,345.5,.22);add(F,boom(1.2),340.6,.4)
# 9
cama(press,345.8,350.4,.8);add(F,ping(74),346,.14);gem(352.9,.35);crk(353.6,.8);crk(354.3,.6);add(F,metal(),357.8,.16);add(F,ping(81),358,.14);add(F,metal(),360.6,.1);crk(362.3,.8);crk(363,.8);crk(363.9,.9);gem(362.2,.4,2.4);cama(press,365.2,372.7,.8);[add(F,ping(62+i*3),x,.1) for i,x in enumerate((368.4,370.4,371.4))];gem(373.6,.22,2.6);tac(376.6,.3);cama(press,378.5,381,.9);tac(381.1,.4)
for x,p in((382.9,5.2),(388,2.95),(390.95,2.95)):
    cama(press,x,x+p*.38,1);tac(x+p*.4,.5);tac(x+p*.5,.45);add(F,metal(),x+p*.5,.15);add(F,filt(noise(int(.6*SR)),900,5000)*np.exp(-T(.6)*6),x+p*.66,.2)
tique(393.5,396.5,8,.25);[add(F,ping(84),396+i*.5,.11) for i in range(5)];cama(press,400.5,405.8,.6);cama(lambda d:agua(d,300,1800),399,405.8,.16);cama(press,406,420,.5);tique(406.2,411,8,.3);sw(411.4);gem(412,.25,2.4);bum(413.3,.5);add(F,ping(69),416,.13);bum(419.3,.6);[add(F,ping(65+x),419.3+i*.2,.13) for i,x in enumerate((0,4,7,12))]
# 10
cama(vent,423.3,430.4,.2);[tac(426+i*.13,.25) for i in range(12)];cama(gorg,427.5,430,.2);tique(430.8,432.5,5,.3);cama(press,433.3,435.4,.8);add(F,ping(72),435.4,.13);sw(435.8);cama(guin,440.6,443.5,.9);add(F,swish(2.2,60,600),440.8,.6);bum(443.5,.6);cama(fund,441,453.6,.5);gem(459.6,.4,2.2);bum(461.5,.5);cama(mar,462,478,.35);[add(F,metal(),x,.13) or add(F,ping(76),x,.13) for x in(464.5,467.2,471.2,474.9)];add(F,swish(2,60,600),482.5,.5);cama(fund,482,485.9,.5);cama(mar,485.9,TOT-.3,.5);cama(vent,490,TOT-.3,.2);add(F,sob(1.6),490.3,.13)
M=M[:N];F=F[:N];tt=np.arange(N,dtype=np.float32)/SR
bum(494.7,.35);add(F,ping(69),495.3,.12);add(F,ping(76),495.9,.12);[add(F,ping(65+x),503.4+i*.18,.1) for i,x in enumerate((0,4,7))]
env=np.interp(tt,[0,.4,107.5,107.95,110.4,111.2,333.9,334.8,337.4,338.6,TOT-2.2,TOT],[.3,1,1,.35,.4,1,1,.15,.3,1,1,0]);
M*=env[:,None];F*=np.interp(tt,[0,.1,TOT-1.2,TOT],[0,1,1,0])[:,None]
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
