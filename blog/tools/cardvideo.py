#!/usr/bin/env python3
"""카드뉴스를 저절로 넘어가는 영상(mp4, 소리 없음)으로. python3 blog/tools/cardvideo.py 출력.mp4 초,초,... 카드1.jpg 카드2.jpg ..."""
import sys,subprocess
out,sec,im=sys.argv[1],[float(x) for x in sys.argv[2].split(",")],sys.argv[3:];assert len(sec)==len(im)
F=.6;a=["ffmpeg","-y","-loglevel","error"]
for s,f in zip(sec,im):a+=["-loop","1","-framerate","30","-t",str(s+F),"-i",f]
T=sum(sec)+F;g="".join(f"[{i}]scale=1080:1350,setsar=1,format=yuv420p[v{i}];" for i in range(len(im)))
p,o="v0",0
for i in range(1,len(im)):
    o+=sec[i-1];g+=f"[{p}][v{i}]xfade=transition=slideleft:duration={F}:offset={o:.2f}[x{i}];";p=f"x{i}"
g+=f"color=c=0xE97132:s=1080x10:r=30:d={T}[bar];[{p}][bar]overlay=x='-W+W*t/{T}':y=0:shortest=1,format=yuv420p[o]"
subprocess.run(a+["-filter_complex",g,"-map","[o]","-c:v","libx264","-preset","veryfast","-crf","21","-movflags","+faststart",out],check=True)
