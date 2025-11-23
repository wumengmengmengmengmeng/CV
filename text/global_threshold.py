import os
import cv2

img = cv2.imread(os.path.join('.','0519.jpg'))
resized_img = cv2.resize(img,(640,640))#对应的是（宽度，高度）
#全局简单阈值 处理
img_gray = cv2.cvtColor(resized_img,cv2.COLOR_BGR2GRAY)#将彩色 BGR 图像转换为灰度单通道图
#设置阈值80 最大值255 阈值之下设为0
ret,thresh = cv2.threshold(img_gray,80,255,cv2.THRESH_BINARY)#阈值的二值化

#ret 实际使用的阈值 thresh处理后的图像
thresh = cv2.blur(thresh,(10,10))#模糊处理 模糊可把
ret,thresh = cv2.threshold(thresh,80,255,cv2.THRESH_BINARY)

cv2.imshow('resized_img',resized_img)
cv2.imshow('thresh',thresh)
cv2.waitKey(0)