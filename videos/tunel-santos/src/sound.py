# Trilha e efeitos próprios, sintetizados. Uso: sound.py <pasta dos blocos mp3> <tempos.json> <saida.wav>
import numpy as np, wave, sys, subprocess, json, re, unicodedata
SR=44100;TT=json.load(open(sys.argv[2]));TOT=490.5;N=int(TOT*SR);rng=np.random.default_rng(11)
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
P={1:([Dm,Bb,Gm,A7],.85,1,1.05,1300),2:([Fa,Do,Dm,Bb],.9,1,.95,1350),3:([Dm,Gm,Bb,A7],.8,1,1,1250),4:([Dm,Fa,Do,Gm],1,1,1,1300),5:([Bb,Fa,Do,Dm],.8,1.1,1,1400),6:([Fa,Dm,Bb,Do],1,1.05,.98,1400),7:([Bb,Do,Dm,Fa],.75,1.1,1,1450),8:([Dm,Bb,Gm,A7],1,1,1.08,1250),9:([Dm,Bb,Fa,Do],.95,1.1,1.05,1400),10:([Gm,Dm,Bb,A7],.9,1,1,1300),11:([Bb,Fa,Do,Dm],.75,1.1,1.05,1500)}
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

o=lambda x:x+29.08
def C2(x,a,b,g): cama(x,o(a),o(b),g)
def moeda(t): add(F,metal(),t,.12);add(F,ping(76),t,.12)
# 1
apito(.15,.13);cama(mar,0,2.1,.5);cama(guin,0,2.1,.5);bum(.2,.6);sw(2.15);cama(vent,2.1,4.2,.2);martelo(2.2,4.2,.5,.1);sw(4.25);cama(mar,4.2,6.6,.5);cama(guin,4.2,6.6,.6);add(F,swish(1.8,60,700),6.3,.7);cama(gorg,6.6,13.4,.4);cama(fund,6.6,13.4,.5);bum(7.2,.7);bum(13.1,.6);sw(13.45);cama(fund,13.4,20.2,.6);cama(press,13.6,19.4,.6);bum(19.35,.7);add(F,ping(69),17.3,.12);sw(20.2);cama(guin,20.2,22.4,.5);cama(lambda d:agua(d,500,5200,.1),22.45,25.3,.55);bum(22.9,.5);sw(25.3);cama(press,26.2,28.6,1);bum(26.9,.8)
# 2
cama(mar,29,54.9,.3);cama(guin,29,36,.45);add(F,ping(74),31.6,.12);add(F,ping(62),36.7,.13);sw(38.1);add(F,swish(3,150,1100),40.3,.45);add(F,ping(69),41.2,.12);apito(44.6,.2);cama(guin,44.4,50.8,.7);apito(48.6,.12);sw(50.8);cama(fund,50.8,54.9,.35);[add(F,ping(65+i%3*4),51+i*.5,.05) for i in range(6)];sw(55);cama(lambda d:train(d),55.2,66.4,.3);[tac(56+i*.42,.14) for i in range(24)];add(F,ping(72),55.6,.12);add(F,ping(81),58.5,.12);add(F,ping(81),58.8,.12);add(F,ping(69),61,.12);sw(66.6);bum(67.5,.5)
# 3
cama(mar,66.6,110,.25);apito(70,.2);bum(71.9,.6);cama(guin,69.6,78.5,.6);sw(74.5);add(F,swish(1.6,100,900),80.1,.4);add(F,ping(74),80.6,.13);cama(guin,82.9,87.3,.5);tac(84.9,.3);add(F,swish(3,80,900),87.5,.55);cama(vent,87.3,93.5,.25);bum(91.3,.6);sw(93.6);bum(94.6,.6);bum(97.7,.5);apito(98,.14);add(F,swish(2,60,700),100.6,.55);cama(fund,102,107.7,.45);add(F,ping(69),103.1,.12);add(F,ping(74),104.8,.13);add(F,swish(2.4,50,500),107.6,.7);cama(fund,108,111.4,.6);bum(109.1,.8)
# 4
gem(111.8,.3);gem(112.9,.3);cama(mar,111.5,114.1,.3);sw(114.15);cama(fund,114,130,.45);add(F,hit(),114.3,.4);cama(gorg,116.6,120.6,.25);add(F,hit(),116.7,.4);cama(guin,120.8,130,.9);[add(F,drill(.48),121+i*.5,.3) for i in range(17)];rocks(121,8,30,.25);gem(126,.35,2.4);crk(128.6,.6);bum(125.4,.5);sw(130.1);add(F,swish(1.6,150,1200),130.3,.4);add(F,swish(2.6,70,700),132.2,.6);add(F,ping(62),132.4,.12);sw(136.4);cama(mar,136.4,142.6,.3);cama(guin,136.6,142.5,.7);rocks(138,4,20,.35);add(F,ping(69),138.4,.12);cama(gorg,142.5,144.6,.5);bum(144.4,.5);sw(144.7);add(F,hit(),146.1,.6);tac(147.1,.4);cama(guin,146.9,149,.4);cama(guin,149,158.6,.7);[rocks(149.4+i*1.9,.8,9,.4) for i in range(5)];add(F,ping(72),151.2,.13);bum(154.2,.6);cama(mar,149,158.6,.25)
# 5
sw(158.8);[add(F,boom(1),161.2+i*.76,.4,(i-2.5)/4) for i in range(6)];add(F,ping(72),161.4,.12);cama(fund,159,165.9,.4);sw(166);cama(mar,166,178,.3);add(F,ping(69),166.8,.12);tique(169.7,172,12,.25);sw(173.3);add(F,ping(65),173.6,.13);cama(lambda d:fund(d)*2,173.8,177.2,.9);bum(175.1,1);crk(175.3,1);crk(176,.8);gem(175.4,.5,2);rocks(175.6,2.4,40,.5);bum(177,.9);add(F,swish(1.6,200,2400),177,.5);bum(178.5,.4);cama(fund,178.3,184.2,.4);cama(lambda d:train(d),179.8,184.4,1);add(F,ping(74),180.3,.12);sw(184.3);apito(184.5,.12);cama(mar,184.3,187.8,.35);bum(184.6,.5)
# 6
sw(o(158.7));[tac(o(158.9+i*.22),.4) for i in range(6)];[add(F,swish(.9,200,1600),o(x),.35) for x in(161.1,163.4)];add(F,ping(74),o(161.9),.12);add(F,ping(74),o(164),.12);C2(vent,160.9,170,.2);martelo(o(161),o(170),.9,.07);add(F,ping(69),o(165.4),.11);bum(o(167.3),.5);sw(o(170));C2(guin,170,180.2,.45);[add(F,ping(x),o(y),.12) for x,y in((69,171),(72,173.8),(76,176.6))];sw(o(180.3));C2(guin,180.3,192.9,.6);martelo(o(180.5),o(192.8),.47,.11);[add(F,drill(.4),o(181+i*1.7),.2,(-1)**i*.4) for i in range(7)];add(F,ping(69),o(182.3),.12);bum(o(188),.5);add(F,ping(62),o(190.1),.12);sw(o(193));add(F,swish(1.6,80,800),o(195.3),.5);bum(o(196.95),.9);add(F,metal(),o(197),.2);C2(vent,198,202.3,.15);add(F,ping(69),o(198.6),.12);sw(o(202.3));C2(lambda d:agua(d,500,4000,.2),202.4,206.8,.3);pingos(o(202.4),o(206.8),40,.14);tac(o(203.9),.3);C2(lambda d:agua(d,200,3600,.3),206.9,213.4,.7);bum(o(207),.7)
# 7
C2(gorg,209.8,214.4,.4);gem(o(211),.3,2);bum(o(211.3),.7);C2(mar,209.8,214.4,.3);sw(o(214.4));add(F,swish(.7,300,2200),o(216.5),.35);add(F,filt(noise(int(.8*SR)),400,5000)*np.exp(-T(.8)*6),o(217.1),.6);pingos(o(217.1),o(219),26,.25);C2(gorg,217.2,224.9,.2);add(F,ping(74),o(217.3),.12);add(F,sob(1.8),o(221.8),.14);sw(o(224.9));add(F,swish(2,80,900),o(225),.5);C2(press,226.5,229.6,.6);add(F,ping(72),o(226.8),.12);C2(gorg,229,231,.4);bum(o(229.9),.5);[add(F,ping(65+x),o(232.2+i*.12),.11) for i,x in enumerate((0,4,7))];C2(mar,229,239,.3);add(F,ping(69),o(236.5),.12);apito(o(239.2),.2);C2(guin,239,256,.65);C2(mar,239,256,.35);tac(o(241.1),.3);gem(o(245.7),.25,2);sw(o(248.1));add(F,ping(69),o(249.3),.12);add(F,ping(62),o(253.9),.11)
# 8
bum(o(256.6),.8);C2(mar,256.5,265,.3);bum(o(261.5),.9);apito(o(261.7),.12);tique(o(265.6),o(273.6),32,.3);[add(F,boom(1.1),o(266.6+i*1.43),.45,(i-2.5)/4) for i in range(6)];add(F,ping(69),o(265.8),.12);add(F,ping(74),o(268.3),.12);sw(o(274));C2(fund,274,288,.45);C2(lambda d:agua(d,150,1500,.5),275,277.8,.45);sw(o(278.4));C2(lambda d:agua(d,250,2400,.4),281,286,.5);C2(gorg,281,286.4,.45);add(F,ping(69),o(285.7),.12);C2(fund,288.5,304.9,.7);C2(guin,288.5,299.8,.5);C2(gorg,288.6,299.8,.3);[add(F,ping(84),o(291.2+i*.55),.09) for i in range(5)];bum(o(293.9),.5);gem(o(295.8),.4,2);add(F,ping(72),o(298.6),.12);C2(press,300,304.4,.6);bum(o(304.3),.8)
# 9
sw(o(305));C2(fund,305,354,.5);add(F,ping(69),o(307.7),.12);add(F,swish(1.8,150,1000),o(309.6),.35);C2(press,311.9,314.6,.8);bum(o(314.55),.6);gem(o(314.7),.25,1);add(F,sob(1.4),o(316.6),.14);C2(gorg,316.6,321.6,.25);C2(lambda d:agua(d,300,3200,.3),321.8,325.6,.5);C2(guin,321.7,325.8,.7);add(F,ping(74),o(321.9),.12);add(F,swish(2.2,60,800),o(323.8),.7);bum(o(324),.7);C2(press,324,331,.8);add(F,ping(62),o(328.4),.12);bum(o(331.3),.9);C2(press,331.3,338,1.2);gem(o(332.6),.45,2.4);gem(o(335.2),.4,2);bum(o(336.75),1);add(F,metal(),o(336.8),.2);C2(press,338,344,.7);tac(o(338.2),.3);[add(F,hit(),o(341.2+i*.18),.5) for i in range(2)];add(F,metal(),o(341.45),.2);sw(o(344.7));add(F,swish(1.4,200,1400),o(345),.4);tac(o(346.4),.5);[add(F,drill(.48),o(347.6+i*.5),.3) for i in range(6)];C2(lambda d:filt(noise(int(d*SR)),2000,8000)*np.minimum(1,T(d)/.1)*np.minimum(1,(d-T(d))/.2),347.6,350.4,.16);bum(o(350.5),.6);C2(guin,350.7,354.2,.5);[add(F,ping(65+x),o(351+i*.12),.12) for i,x in enumerate((0,4,7,12))]
# 10
sw(o(354.3));C2(fund,354.2,383,.55);C2(gorg,358.8,369.6,.35);crk(o(362.3),.6);bum(o(362.3),.5);martelo(o(364.8),o(369.4),.6,.1);add(F,ping(69),o(359),.11);C2(gorg,369.8,374,.35);gem(o(372),.25,1.6);C2(lambda d:agua(d,250,2000,.3),374.4,375.8,.5);C2(lambda d:agua(d,90,900,.3),375.8,377.4,.7);bum(o(377.3),.6);bum(o(379),.6);add(F,ping(72),o(381.3),.13);C2(press,385,391.8,.4);add(F,ping(69),o(385.1),.11);C2(lambda d:agua(d,150,1500,.3),392.4,393.8,.6);rocks(o(393.8),3,70,.55);add(F,metal(),o(396.9),.2);[add(F,TK,o(397.6+i*.09),.35) or add(F,metal(),o(397.6+i*.09),.05) for i in range(20)];bum(o(399.48),1.1);crk(o(399.5),.9);rocks(o(399.5),1.2,20,.5);tac(o(400.4),.5);C2(mar,396.8,402.6,.3)
# 11
C2(mar,402.8,407.1,.4);bum(o(404.9),.6);C2(guin,407.2,420,.45);tac(o(407.4),.3);moeda(o(409.95));[add(F,hit(),o(x),.5) or add(F,ping(y),o(x),.13) for x,y in((414.3,65),(416.1,69),(418.1,74))];C2(gorg,416.1,418,.3);sw(o(420.4));add(F,ping(62),o(420.6),.12);[tac(o(x),.45) for x in(422.7,424.3)];[add(F,filt(noise(int(.12*SR)),1500,9000)*np.exp(-T(.12)*40),o(425.3+i*.59),.4) for i in range(5)];add(F,ping(65),o(428),.12);bum(o(432.25),.7);sw(o(434.4));C2(guin,434.4,439,.5);tique(o(436.3),o(438.6),10,.3);[add(F,ping(69+x),o(438.7),.1) for x in(0,5)];C2(lambda d:band(d,60,900,.3),439.1,441.3,.5);sw(o(441.4));apito(o(441.8),.22);C2(mar,441.3,445.4,.5);C2(guin,441.3,445.4,.6);C2(lambda d:band(d,60,900,.3),445.4,447.6,.5);add(F,sob(1.6),o(445.5),.13);sw(o(447.6));gem(o(449),.3);cama(mar,o(447.6),TOT-.3,.5);cama(vent,o(452),TOT-.3,.2);add(F,ping(74),o(449.3),.12);add(F,ping(79),o(449.9),.12)
M=M[:N];F=F[:N];tt=np.arange(N,dtype=np.float32)/SR
env=np.interp(tt,[0,.4,174.6,175.1,178,179.2,428,428.5,431,432.2,TOT-2.2,TOT],[.3,1,1,.3,.35,1,1,.35,.4,1,1,0]);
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
for p in range(1,12):
    a=int(B[p]*SR);z=int((B[p]+TT['dur'][p-1])*SR);print(p,'voz-fundo dB',round(20*np.log10(r(v[a:z]*.16)/r(bg[a:z])),1),'pico fundo 1s',round(20*np.log10(.16*r(v[a:z])/max(r(bg[i:i+SR]) for i in range(a,z,SR))),1))
