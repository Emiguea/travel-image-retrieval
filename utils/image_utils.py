import os
from PIL import Image
from flask import current_app

def allowed_file(filename):
    # 检查文件扩展名是否允许
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

def save_uploaded_file(file):
    # 保存上传的文件
    if not os.path.exists(current_app.config['UPLOAD_FOLDER']):
        os.makedirs(current_app.config['UPLOAD_FOLDER'])
    
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)
    return filepath

def preprocess_image(img, target_size=(224, 224)):
    # 图像预处理
    # 调整大小
    img = img.resize(target_size)
    # 转换为 RGB 模式
    if img.mode != 'RGB':
        img = img.convert('RGB')
    return img

def get_image_paths(directory):
    # 获取目录下所有图像的路径
    image_paths = []
    for root, _, files in os.walk(directory):
        for file in files:
            if allowed_file(file):
                image_paths.append(os.path.join(root, file))
    return image_paths