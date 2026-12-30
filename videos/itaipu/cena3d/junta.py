import subprocess
L=[('p0',0,0,58),('p1',58,58,77),('x1',77,77,84),('p1',58,84,91),('x2',91,91,108),('p1',58,108,116),('p2',116,116,174),('p3',174,174,232),('p4',232,232,268),('x3',268,268,275),('p4',232,275,290),('p5',290,290,321),('x4',321,321,355),('p6',348,355,406),('p7',406,406,416.5)]
inp=[];f='';
for i,(n,b,a,z) in enumerate(L):
    inp+=['-i',f'partes/{n}.mp4'];f+=f'[{i}:v]trim=start_frame={round((a-b)*24)}:end_frame={round((z-b)*24)},setpts=PTS-STARTPTS[v{i}];'
f+=''.join(f'[v{i}]' for i in range(len(L)))+f'concat=n={len(L)}:v=1,scale=2560:1440:flags=lanczos,format=yuv420p[v]'
subprocess.run(['ffmpeg','-loglevel','error','-stats','-y',*inp,'-i','som_n.wav','-filter_complex',f,'-map','[v]','-map',f'{len(L)}:a','-r','24','-c:v','libx264','-preset','medium','-crf','20','-maxrate','5200k','-bufsize','10M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','entrega/tmp.mp4'],check=True)
open('junta.ok','w')
