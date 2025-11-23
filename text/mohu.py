import cv2
import os
img = cv2.imread(os.path.join('.','test.jpg'))
resized_img = cv2.resize(img,(1000,1000))#裁剪图片 对应的是（宽度，高度）
k_size = 7
img_blur = cv2.blur(resized_img,(k_size,k_size))#模糊尺寸
img_gaussian_blur = cv2.GaussianBlur(resized_img,(k_size,k_size),3)
img_median_blur = cv2.medianBlur(resized_img,k_size)

cv2.imshow('resized_img',resized_img)
cv2.imshow('img_faussian_blur',img_gaussian_blur)
cv2.imshow('img_median_blur',img_median_blur)
cv2.imshow('img_blur',img_blur)
cv2.waitKey(0)