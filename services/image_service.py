import os
import numpy as np
from PIL import Image
import torch
import torchvision.models as models
import torchvision.transforms as transforms
from annoy import AnnoyIndex
from utils.image_utils import preprocess_image as utils_preprocess_image, get_image_paths
from flask import current_app

class ImageService:
    def __init__(self):
        # 加载预训练模型
        self.model = models.resnet50(pretrained=True)
        self.model = torch.nn.Sequential(*list(self.model.children())[:-1])  # 移除最后一层分类层
        self.model.eval()  # 设置为评估模式
        # 初始化向量索引
        self.vector_dim = 2048  # ResNet50 输出特征维度
        self.index = AnnoyIndex(self.vector_dim, 'angular')
        self.image_paths = []
        # 加载现有索引（如果存在）
        self._load_index()
        # 初始化图像库
        self._init_image_library()
    
    def _load_index(self):
        # 加载向量索引的逻辑
        index_path = 'vector_index.ann'
        if os.path.exists(index_path):
            try:
                self.index.load(index_path)
                # 加载图像路径
                paths_path = 'image_paths.txt'
                if os.path.exists(paths_path):
                    with open(paths_path, 'r') as f:
                        self.image_paths = [line.strip() for line in f]
            except Exception as e:
                print(f"Error loading index: {e}")
    
    def _save_index(self):
        # 保存向量索引
        index_path = 'vector_index.ann'
        self.index.build(10)  # 10棵树
        self.index.save(index_path)
        # 保存图像路径
        paths_path = 'image_paths.txt'
        with open(paths_path, 'w') as f:
            for path in self.image_paths:
                f.write(path + '\n')
    
    def _init_image_library(self):
        # 初始化图像库，将图像添加到索引
        image_dir = 'static/images'
        if os.path.exists(image_dir):
            image_paths = get_image_paths(image_dir)
            for image_path in image_paths:
                self.add_image_to_index(image_path)
            # 保存索引
            if image_paths:
                self._save_index()
    
    def preprocess_image(self, img):
        # 图像预处理
        img = utils_preprocess_image(img)
        transform = transforms.Compose([
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        img_tensor = transform(img)
        img_tensor = img_tensor.unsqueeze(0)  # 添加批次维度
        return img_tensor
    
    def extract_features(self, img):
        # 提取图像特征
        img_tensor = self.preprocess_image(img)
        with torch.no_grad():
            features = self.model(img_tensor)
        features = features.squeeze().numpy()
        return features.flatten()
    
    def retrieve_similar_images(self, image_file, top_k=10):
        # 生成缓存键
        import hashlib
        image_file.seek(0)
        image_hash = hashlib.md5(image_file.read()).hexdigest()
        image_file.seek(0)
        cache_key = f"retrieval:{image_hash}:{top_k}"
        
        # 尝试从缓存获取结果
        from flask import current_app
        if current_app and hasattr(current_app, 'cache'):
            cached_result = current_app.cache.get(cache_key)
            if cached_result:
                return cached_result
        
        # 读取上传的图像
        img = Image.open(image_file)
        # 提取特征
        query_features = self.extract_features(img)
        # 检索相似图像
        indices = self.index.get_nns_by_vector(query_features, top_k)
        # 构建结果
        results = []
        for idx in indices:
            if idx < len(self.image_paths):
                results.append({
                    'image_path': self.image_paths[idx],
                    'score': 0.0  # 可以根据需要计算相似度分数
                })
        
        # 缓存结果
        if current_app and hasattr(current_app, 'cache'):
            current_app.cache.set(cache_key, results, timeout=300)  # 缓存5分钟
        
        return results
    
    def add_image_to_index(self, image_path):
        # 添加图像到索引
        try:
            img = Image.open(image_path)
            features = self.extract_features(img)
            idx = len(self.image_paths)
            self.image_paths.append(image_path)
            self.index.add_item(idx, features)
        except Exception as e:
            print(f"Error adding image {image_path}: {e}")