import cv2
import os

img = cv2.imread(os.path.join('.','dog.jpg'))
print(img.shape)#打印尺寸
cropped_img = img[400:880,450:980]#指定区间进行裁剪
cv2.imshow('cropped_img',cropped_img)
cv2.imshow('img',img)
cv2.waitKey(0)
