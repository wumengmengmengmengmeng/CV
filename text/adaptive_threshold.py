import cv2
import os 
img = cv2.imread(os.path.join('.','0519.jpg'))
resized_img = cv2.resize(img,(500,600))
img_gray = cv2.cvtColor(resized_img,cv2.COLOR_BGR2GRAY)

thresh = cv2.adaptiveThreshold(img_gray,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY,15,8)
#自适用阈值 根据每个像素周围的局部领域来计算一个不同的阈值 每个像素都有自己的阈值   blocksize 必须是奇数 且大于1 

cv2.imshow('img',resized_img)
cv2.imshow('thresh',thresh)
cv2.waitKey(0)
cv2.imwrite(r'D:\VS CODE\CV\text\thresh_result.jpg', thresh)#下载二值化的图像
