import cv2
import os

# 读入两张图片
img_cat = cv2.imread(os.path.join('.', 'bird.jpg'))
img_dog = cv2.imread(os.path.join('.', 'dog.jpg'))  # 注意拼写！

# 检查是否成功读取
if img_cat is None:
    raise FileNotFoundError("无法读取 bird.jpg，请检查文件路径或文件名。")
if img_dog is None:
    raise FileNotFoundError("无法读取 dog.jpg，请检查文件路径或文件名。")

# 确保尺寸一致
if img_cat.shape != img_dog.shape:
    # 尺寸不一样时需要调整
    img_dog = cv2.resize(img_dog, (img_cat.shape[1], img_cat.shape[0]))

# 融合，两张图权重分别为 0.4 和 0.6
res = cv2.addWeighted(img_cat, 0.4, img_dog, 0.6, 0)

# 显示结果
cv2.imshow('融合结果', res)
cv2.waitKey(0)
cv2.destroyAllWindows()
