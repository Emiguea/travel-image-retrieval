from flask import request, jsonify, render_template
from controllers import image_controller, history_controller

def setup_routes(app):
    # 前端页面路由
    @app.route('/', methods=['GET'])
    def index():
        return render_template('index.html')
    
    @app.route('/history', methods=['GET'])
    def history():
        return render_template('history.html')
    
    # API 路由
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({'status': 'ok'})
    
    # 图像检索相关路由
    app.route('/api/retrieve', methods=['POST'])(image_controller.retrieve_images)
    
    # 历史记录相关路由
    app.route('/api/history', methods=['GET'])(history_controller.get_history)
    app.route('/api/history/<int:history_id>', methods=['GET'])(history_controller.get_history_detail)
    app.route('/api/history', methods=['POST'])(history_controller.add_history)
    app.route('/api/history/<int:history_id>', methods=['DELETE'])(history_controller.delete_history)