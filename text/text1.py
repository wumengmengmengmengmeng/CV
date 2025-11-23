import cv2
import numpy as np #OpenCV读入的图像在Python中就是一个NumPy.ndarray 对象

img = cv2.imread('test.jpg')
print(type(img))#读取图像类型 
print(img.shape)#数组维度信息 行数（高度），列数（宽度），通道数（蓝色分量 绿色分量 红色分量）
print(img.dtype)#数据类型
#通道数 1 灰色图像 3 彩色图像 4 带透明度的彩色图像
#图像像素 [0,255]
#二值图像 [0,1] 在有的16位像素组成的图像中 0 to 65535
#图像都是 像素组成的 大多数情况下像素的值范围是从0到255