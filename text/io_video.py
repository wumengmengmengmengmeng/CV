import cv2
import os #构建跨平台路径
# read video
video_path = os.path.join('.','data','mokey.mp4')

video = cv2.VideoCapture(video_path)#创建 VideoCapture对象并赋值给变量video
#visualize video
ret = True 
while ret:
    ret,frame = video.read()#red 为一个布尔值，读取到帧数为真 否则为假
    #如果成功 frame是一个numpy.ndarray，如果失败frame为None
    if ret:
        cv2.imshow('frame',frame)
        cv2.waitKey(20)
video.release()#释放资源
cv2.destroyAllWindows()