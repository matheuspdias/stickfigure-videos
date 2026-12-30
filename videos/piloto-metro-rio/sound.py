# Trilha e efeitos próprios, sintetizados. Uso: sound.py voz.mp3 saida.wav
import numpy as np, wave, sys, subprocess
SR=44100;TOT=78;N=TOT*SR;rng=np.random.default_rng(4);M=np.zeros((N+SR*8,2));F=M.copy()
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def filt(x,lo,hi):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(x))
def add(B,x,t,g=1,pan=0):
    i=int(t*SR);n=min(len(x),len(B)-i);B[i:i+n,0]+=x[:n]*g*(1-max(0,pan));B[i:i+n,1]+=x[:n]*g*(1+min(0,pan))
def pad(ms,d):
    t=T(d);e=np.minimum(1,t/1.8)*np.minimum(1,(d-t)/1.8);return filt(sum(np.sin(2*np.pi*hz(m)*(1+c)*t+m)+.35*np.sin(4*np.pi*hz(m)*(1+c)*t) for m in ms for c in(-.0018,.0018)),40,1100)*e/len(ms)
def pluck(m):
    t=T(2.2);return sum(np.sin(2*np.pi*hz(m)*k*t)*np.exp(-t*(2.6+2*k))/k**1.7 for k in range(1,6))*np.minimum(1,t/.006)
CH=[(50,57,62,65),(46,53,58,65),(53,57,60,65),(48,55,60,64)]
for i in range(12):
    t=i*6.5;c=CH[i%4];add(M,pad(c,8.2),t,.26);add(M,pad((c[0]-12,),8.2),t,.22)
    if t<69:
        for j in range(8): add(M,pluck((c+(c[1],))[(j*3)%4]+12),t+j*.8125,.075,(-1)**j*.4)
def boom(g=1):
    t=T(3.2);return np.tanh(1.5*np.sin(2*np.pi*(38*t+2.6*(1-np.exp(-16*t))))*np.exp(-t*2.6))+filt(rng.standard_normal(len(t)),50,650)*np.exp(-t*2.4)*1.5*np.minimum(1,t/.004)
add(F,boom(),18.8,.6);add(F,boom(),43.4,.75)
for i in range(6): add(F,boom()[:int(1.4*SR)]*np.linspace(1,0,int(1.4*SR)),53.6+.62*i,.17,.4-.13*i)
def band(d,lo,hi,a=.4): t=T(d);return filt(rng.standard_normal(len(t)),lo,hi)*np.minimum(1,t/a)*np.minimum(1,(d-t)/a)
add(F,band(7.4,60,420,1),0,.35)                                    # cidade
t=T(2.6);add(F,filt(rng.standard_normal(len(t)),60,380)*np.sin(np.pi*t/2.6)**2,4.5,.8)   # trem
t=T(3.9);add(F,(filt(rng.standard_normal(len(t)),30,170)*1.6+.25*np.sin(2*np.pi*43*t))*np.minimum(1,t/.3)*np.minimum(1,(3.9-t)/.2)*np.where(t>3.25,.35,1),7.3,.7)
t=T(.5);add(F,np.sin(2*np.pi*(70*t+2*(1-np.exp(-20*t))))*np.exp(-t*8),10.6,.6)
t=T(1.6);add(F,filt(rng.standard_normal(len(t)),200,1300)*np.sin(np.pi*t/1.6)**2,20.1,.8)          # corte
for i in range(34): 
    d=T(.12);f0=700+rng.random()*900;add(F,np.sin(2*np.pi*(f0*d+1800*d*d))*np.exp(-d*38),26.9+i*.075+rng.random()*.05,.06,rng.random()-.5)
for i in range(7):                                                  # perfuração
    d=.5;t=T(d);add(F,filt(rng.standard_normal(len(t)),180,1500)*(.5+.5*np.sign(np.sin(2*np.pi*31*t)))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.08),37.9+i*.5,.42)
for i in range(7): t=T(.09);add(F,np.sin(2*np.pi*(900+60*i)*t)*np.exp(-t*50),41.5+i*.13,.12)
for i in range(26): t=T(.2);add(F,filt(rng.standard_normal(len(t)),120,900)*np.exp(-t*26),43.75+rng.random()**1.6*3.3,.5*rng.random(),rng.random()-.5)
add(F,band(3,50,260),44.9,.9)
for i in range(3): t=T(.7);add(F,sum(np.sin(2*np.pi*q*t)*np.exp(-t*w) for q,w in((294,9),(521,12),(846,19)))*np.minimum(1,t/.003),49.2+i*.4,.10)
add(F,band(2.7,500,2600,.25),50.6,.22)
t=T(2.4);add(F,filt(rng.standard_normal(len(t)),60,380)*np.minimum(1,t/1.5)*np.minimum(1,(2.4-t)/.5),56.5,.5)
for k in range(5): t=T(.5);add(F,np.sin(2*np.pi*620*t)*np.exp(-t*9)*np.minimum(1,t/.01),66+k/.62*1.0 if k<2 else 69.2,.08 if k<2 else 0)
M=M[:N];F=F[:N];tt=np.arange(N)/SR
M*=(np.interp(tt,[0,.4,69.3,71,76,78],[0,1,1,.65,.6,0]))[:,None];F*=np.interp(tt,[0,.2,77,78],[0,1,1,0])[:,None]
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.float32);v[:min(N,len(x))]=x[:N];v/=np.sqrt(np.mean(v[np.abs(v)>.02]**2))
env=np.sqrt(np.maximum(0,np.convolve(np.pad(v**2,(0,0)),np.ones(441)/441,'same')));k=np.interp(tt,tt[::441],env[::441]);duck=1-.45*np.clip(k,0,1)
r=lambda a:np.sqrt(np.mean(a**2))
print('rms musica',r(M),'fx',r(F))
y=v[:,None]*.16+M*(.03/r(M))*duck[:,None]+F*(.034/r(F))*duck[:,None]
y=np.tanh(y*1.1);y*=.8/np.abs(y).max()
w=wave.open(sys.argv[2],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes())
