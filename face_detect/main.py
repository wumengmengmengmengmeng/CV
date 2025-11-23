import cv2
import mediapipe as mp# 其中的库 face_detection 模块进行人脸检测
import os
import argparse#命令行解析

# 检测人脸 画框图 模糊处理 
def process_img(img,face_detection):
    H,W, _ =img.shape

    img_rgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)#将BGR转换为RGB（mediapipe要求）

    out = face_detection.process(img_rgb)


    #print(out.detection)
    if out.detections is not None:

        for detection in out.detections:
            location_data = detection.location_data
            bbox = location_data.relative_bounding_box

            x1,y1,w,h = bbox.xmin,bbox.ymin,bbox.width,bbox.height

            x1 = int(x1 * W)
            y1 = int(y1 * H)
            w = int(w * W)
            h = int(h* H)
            img = cv2.rectangle(img,(x1,y1),(x1+w,y1+h),(0,255,0),10)
            #blur faces
            img[y1:y1+h,x1:x1+w,:] = cv2.blur(img[y1:y1+h,x1:x1+w,:] ,(30,10))#模糊处理

    return img
#命令行  #设置模式
  
args = argparse.ArgumentParser()

args.add_argument("--mode",default = 'webcam')
args.add_argument("--filePath",default=None)

args = args.parse_args()

output_dir = './output'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

#detect faces   分三种模式 image / video /webcam
mp_face_detection = mp.solutions.face_detection

with mp_face_detection.FaceDetection(model_selection = 0,min_detection_confidence = 0.2) as face_detection:
    if args.mode in ["image"]:
        #read image
        img = cv2.imread(args.filePath)
    
        img = process_img(img,face_detection)
        #save_image
        cv2.imwrite(os.path.join(output_dir,'output.png'),img)    


    elif args.mode in ['video']:

        cap = cv2.VideoCapture(args.filePath)
        ret,frame = cap.read() 

        output_video = cv2.VideoWriter(os.path.join(output_dir,'output.mp4'),
                                      cv2.VideoWriter_fourcc(*'MP4V'),
                                      25,
                                      (frame.shape[1],frame.shape[0]))

        while ret :
            frame = process_img(frame,face_detection)
           
            output_video.write(frame)

            ret,frame = cap.read()
            
        cap.release()
        output_video.release()
    elif args.mode in ['webcam']:
        cap = cv2.VideoCapture(0)
        ret,frame = cap.read()
        while ret :
            frame = process_img(frame,face_detection)
            cv2.imshow('frame',frame)
            cv2.waitKey(25)
            ret,frame = cap.read()
            if cv2.waitKey(40)& 0xFF == ord('q'):#按下字母Q会退出
                break
        cap.release()