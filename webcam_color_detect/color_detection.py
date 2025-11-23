import cv2
import os
from PIL import Image 
from util import get_limits

green = [0,255,0]#green in BGR colorspace
cap = cv2.VideoCapture(0)#打开摄像头 0 默认摄像头
while True :

    ret,frame = cap.read()#读取视频帧
    hsvImage = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)#转换为HSV空间 HSV空间更适合颜色分割

    lowerLimit,upperLimit = get_limits(color = green)#将BGR转换为HSV阈值对
 
    mask = cv2.inRange(hsvImage,lowerLimit,upperLimit)#根据上下限在HSV中生成mask（掩膜），掩膜中：符合颜色的像素-白色 其他像素-黑色
    
    mask_ = Image.fromarray(mask)#把 OpenCV 产生的二值掩膜 mask（NumPy 数组）转成 PIL 图像
    bbox = mask_.getbbox()#获取掩膜中所有非零像素的最小外接矩形 一步得到所有非零像素的最小外接矩形
    if bbox is not None:
        x1,y1,x2,y2 = bbox
        cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),5)#在原始帧上画绿色矩形框
    #print(bbox)
    cv2.imshow('frame',frame)

    if cv2.waitKey(1)& 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
#读取图像帧 转HSV 生成mask 转PIL图像 调用getbbox() 画框显示