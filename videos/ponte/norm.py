import subprocess,re,sys
a,b=sys.argv[1:]
def m(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
g=-14-m(a)[0]
for _ in range(3):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',a,'-af',f'volume={g}dB,alimiter=limit=0.84:level=false:attack=3:release=60','-ar','48000',b],check=True);r=m(b);print(g,r);g+=-14-r[0]
