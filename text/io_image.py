import cv2
import os

#read image  读取一张图像

image_path = os.path.join('.','data','brid.jpg')
img = cv2.imread(image_path)#opencv 读取图像使用的函数

#write image 写入一张图像
cv2.imwrite(os.path.join('.','data','bird.jpg'),img)
#visualize image可视化图像
cv2.imshow('image',img)#可视化图像就是 展示这张图像
cv2.waitKey(5000)#等待按键 必须写 5000毫秒