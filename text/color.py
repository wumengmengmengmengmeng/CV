import os
import cv2
img = cv2.imread(os.path.join('.','bird.jpg'))#磁盘读取numpy数组

img_rgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)#cvtColor 颜色空间转换函数
img_hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)

cv2.imshow('img_hsv',img_hsv)#显示图像
cv2.imshow('img_rgb',img_rgb)
cv2.imshow('img',img)
cv2.waitKey(0)
