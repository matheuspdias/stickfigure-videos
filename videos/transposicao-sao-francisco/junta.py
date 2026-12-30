import subprocess
L=[('p0',0,0,6),('x1',6,6,15),('p0',0,15,58),('p1',58,58,79),('x2',79,79,86),('p1',58,86,100),('x3',100,100,107),('p1',58,107,116),('p2',116,116,139),('x4',139,139,144),('p2',116,144,172),('x5',172,172,179),('p3',174,179,198),('x6',198,198,208),('p3',174,208,232),('p4',232,232,260),('x7',260,260,267),('p4',232,267,290),('p5',290,290,348),('p6',348,348,357),('x8',357,357,369),('p6',348,369,406),('p7',406,406,448),('x9',448,448,456.5)]
inp=[];f='';
for i,(n,b,a,z) in enumerate(L):
    inp+=['-i',f'partes/{n}.mp4'];f+=f'[{i}:v]trim=start_frame={round((a-b)*24)}:end_frame={round((z-b)*24)},setpts=PTS-STARTPTS[v{i}];'
f+=''.join(f'[v{i}]' for i in range(len(L)))+f'concat=n={len(L)}:v=1,scale=2560:1440:flags=lanczos,format=yuv420p[v]'
subprocess.run(['ffmpeg','-loglevel','error','-stats','-y',*inp,'-i','som.wav','-filter_complex',f,'-map','[v]','-map',f'{len(L)}:a','-r','24','-c:v','libx264','-preset','medium','-crf','20','-maxrate','5200k','-bufsize','10M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','entrega/tmp.mp4'],check=True)
open('junta.ok','w')
