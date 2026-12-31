import sys; sys.path.insert(0,'/home/claude/city')
import cv2,numpy as np
from up import x2
def fin(im,o):
    s=cv2.resize(im,(1512,2688),interpolation=cv2.INTER_AREA) if im.shape[0]>3000 else im
    g=cv2.resize(x2(s),(2160,3840),interpolation=cv2.INTER_AREA).astype(np.float32); b=(cv2.resize(im,(2160,3840),interpolation=cv2.INTER_LANCZOS4) if im.shape[:2]!=(3840,2160) else im).astype(np.float32); bl=cv2.GaussianBlur(b,(0,0),2.0); b=b+.45*(b-bl); m=np.clip(.55*g+.45*b,0,255).astype(np.uint8); cv2.imwrite(f'out/{o}.png',m); cv2.imwrite(f'out/{o}.jpg',m,[cv2.IMWRITE_JPEG_QUALITY,95]); return m
