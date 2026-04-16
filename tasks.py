from app import celery
from services.image_service import ImageService

image_service = ImageService()

@celery.task

def add_image_to_index_task(image_path):
    """异步添加图像到索引"""
    image_service.add_image_to_index(image_path)
    # 重新保存索引
    image_service._save_index()

@celery.task

def batch_add_images_to_index_task(image_paths):
    """批量异步添加图像到索引"""
    for image_path in image_paths:
        image_service.add_image_to_index(image_path)
    # 重新保存索引
    image_service._save_index()