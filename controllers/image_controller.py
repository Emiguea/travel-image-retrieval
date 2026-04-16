from flask import request, jsonify
from services.image_service import ImageService
from services.history_service import HistoryService

image_service = ImageService()
history_service = HistoryService()

def retrieve_images():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        # 处理图像检索
        results = image_service.retrieve_similar_images(image_file)
        
        # 保存历史记录
        history_id = history_service.add_history({
            'query_type': 'image',
            'query_data': image_file.filename,
            'results_count': len(results)
        })
        
        return jsonify({
            'history_id': history_id,
            'results': results
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500