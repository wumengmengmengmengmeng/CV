import os
import cv2

img = cv2.imread(os.path.join('.','whiteboard.png'))
print(img.shape)
#line 
cv2.line(img,(100,150),(300,450),(255,255,0),5)#从坐标a 到坐标b 颜色 线宽
#recrangle
cv2.rectangle(img,(200,400),(600,800),(0,0,100),-1)
#circle
cv2.circle(img,(880,600),200,(0,255,0),10)
#text
cv2.putText(img,'guy base ',(900,600),cv2.FONT_HERSHEY_SIMPLEX,4,(255,255,0),10)# 大小 颜色 粗细
cv2.imshow('img',img)
cv2.waitKey(0)