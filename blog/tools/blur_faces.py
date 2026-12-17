"""현장 사진 얼굴 가리기: python3 blur.py 입력 출력 'x,y,rx,ry x,y,rx,ry ...' (부드러운 타원 흐림)"""
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]);m=np.zeros(im.shape[:2],np.uint8)
for s in sys.argv[3].split():
    x,y,a,b=map(int,s.split(','));cv2.ellipse(m,(x,y),(a,b),0,0,360,255,-1)
m=cv2.GaussianBlur(m,(0,0),5);B=cv2.GaussianBlur(cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),4.2);B=cv2.resize(B,(im.shape[1],im.shape[0]))
a=m[...,None]/255.;cv2.imwrite(sys.argv[2],(im*(1-a)+B*a).astype(np.uint8),[1,90])
