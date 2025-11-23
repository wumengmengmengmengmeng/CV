'''
import cv2
import os
img = cv2.imread(os.path.join('.','1074.jpg'))
img_gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#轮廓处理
ret,thresh = cv2.threshold(img_gray,127,255,cv2.THRESH_TOZERO_INV)#如果像素值 > thresh >127则设为 0,否则保持原值。
contours,hierarchy = cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)#在单通道中寻找轮廓，检索所有轮廓并重构轮廓层级关系
#物体检测

for cnt in contours:
    if cv2.contourArea(cnt) >200:
        #cv2.drawContours(img,cnt,-1,(0,255,0),1)#画出轮廓 颜色 线宽
       x1,y1,w,h =  cv2.boundingRect(cnt)#计算轮廓的外接矩形
       cv2.rectangle(img,(x1,y1),(x1+w,y1+h),(0,255,0),2)#在原图上绘制绿色矩形框
cv2.imshow('img',img)
cv2.imshow('img_gray',img_gray)
cv2.imshow('thresh',thresh)#二值化后的图像

cv2.waitKey(0)
'''
import cv2 
import os 
img = cv2.imread(os.path.join('.','contour.png'))
img_gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
ret,thresh = cv2.threshold(img_gray,127,255,cv2.THRESH_TOZERO_INV)
contours,hierarchy = cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
#物体检测
for cnt in contours:
    if cv2.contourArea(cnt) >200:
        x1,y1,w,h= cv2.boundingRect(cnt)
        cv2.rectangle(img,(x1,y1),(x1+w,y1+h),(0,255,0),2)
cv2.imshow('img',img)
cv2.imshow('img_gray',img_gray)
cv2.imshow('thresh',thresh)