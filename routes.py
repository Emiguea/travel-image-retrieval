from flask import request, jsonify, render_template
from controllers import image_controller, history_controller, favorite_controller

def setup_routes(app):
    @app.route('/', methods=['GET'])
    def index():
        return render_template('index.html')

    @app.route('/history', methods=['GET'])
    def history():
        return render_template('history.html')

    @app.route('/favorites', methods=['GET'])
    def favorites():
        return render_template('favorites.html')

    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({'status': 'ok'})

    app.route('/api/retrieve', methods=['POST'])(image_controller.retrieve_images)

    app.route('/api/history', methods=['GET'])(history_controller.get_history)
    app.route('/api/history/<int:history_id>', methods=['GET'])(history_controller.get_history_detail)
    app.route('/api/history', methods=['POST'])(history_controller.add_history)
    app.route('/api/history/<int:history_id>', methods=['DELETE'])(history_controller.delete_history)

    app.route('/api/favorites', methods=['GET'])(favorite_controller.get_favorites)
    app.route('/api/favorites/<int:favorite_id>', methods=['GET'])(favorite_controller.get_favorite_detail)
    app.route('/api/favorites', methods=['POST'])(favorite_controller.add_favorite)
    app.route('/api/favorites/<int:favorite_id>', methods=['DELETE'])(favorite_controller.delete_favorite)