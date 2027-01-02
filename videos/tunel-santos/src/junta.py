import subprocess
L=[('r00', 0.0, 0.0, 30.0), ('r01', 30.0, 30.0, 60.0), ('r02', 60.0, 60.0, 90.0), ('r03', 90.0, 90.0, 120.0), ('r04', 120.0, 120.0, 150.0), ('r05', 150.0, 150.0, 180.0), ('r06', 180.0, 180.0, 210.0), ('r07', 210.0, 210.0, 240.0), ('r08', 240.0, 240.0, 270.0), ('r09', 270.0, 270.0, 300.0), ('r10', 300.0, 300.0, 330.0), ('r11', 330.0, 330.0, 360.0), ('r12', 360.0, 360.0, 390.0), ('r13', 390.0, 390.0, 420.0), ('r14', 420.0, 420.0, 450.0), ('r15', 450.0, 450.0, 480.0), ('r16', 480.0, 480.0, 490.5)]
inp=[];f='';
for i,(n,b,a,z) in enumerate(L):
    inp+=['-i',f'partes/{n}.mp4'];f+=f'[{i}:v]trim=start_frame={round((a-b)*24)}:end_frame={round((z-b)*24)},setpts=PTS-STARTPTS[v{i}];'
f+=''.join(f'[v{i}]' for i in range(len(L)))+f'concat=n={len(L)}:v=1,scale=2560:1440:flags=lanczos,format=yuv420p[v]'
subprocess.run(['ffmpeg','-loglevel','error','-stats','-y',*inp,'-i','som_n.wav','-filter_complex',f,'-map','[v]','-map',f'{len(L)}:a','-r','24','-c:v','libx264','-preset','medium','-crf','20','-maxrate','5200k','-bufsize','10M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','entrega/tmp.mp4'],check=True)
open('junta.ok','w')
