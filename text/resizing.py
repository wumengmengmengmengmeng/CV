import os 
import cv2
#尺寸调整
img = cv2.imread(os.path.join('.','dog.jpg'))

resized_img = cv2.resize(img,(640,640))#对应的是（宽度，高度）
print(img.shape)
print(resized_img.shape)#打印出来的是（高度，宽度）

cv2.imshow('resized_img',resized_img)
cv2.imshow('img',img)
cv2.waitKey(0)