import cv2
#read webcam
webcam = cv2.VideoCapture(0)#打开电脑自带的摄像头
#visualize webcam
while True :
    ret,frame = webcam.read()
    cv2.imshow('frame',frame)#在窗口中显示图像
    #等待40毫秒，检测键盘输入
    # cv2.waitKey(40) 键盘检测函数
    
    # 0xFF 是为了兼容不同平台 确保只取保留键盘的低八位
   
    if cv2.waitKey(40)& 0xFF == ord('q'):#按下字母Q会退出
        break
#关闭摄像头资源
webcam.release()
cv2.destroyAllWindows()