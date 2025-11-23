import cv2
import os 
import numpy as np
img = cv2.imread(os.path.join('.','dog.jpg'))
resized_img = cv2.resize(img,(640,640))
#边缘检测 Canny 算子
img_edge = cv2.Canny(resized_img,50,100)

img_edge_d = cv2.dilate(img_edge,np.ones((5,5),dtype = np.int8))#膨胀处理


img_edge_e = cv2.erode(img_edge,np.ones((2,2),dtype = np.int8))#腐蚀处理

#cv2.imshow('img',resized_img)
cv2.imshow('img_edge',img_edge)
cv2.imshow ('img_edge_d',img_edge_d)
cv2.imshow('img_edge_e',img_edge_e)

cv2.waitKey(0)
cv2.imwrite(r'D:\VS CODE\CV\text\img_edge_result.jpg', img_edge_d)