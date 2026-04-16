from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_caching import Cache
from config import Config
from routes import setup_routes
from models import init_db
from celery_config import make_celery

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# 初始化缓存
cache = Cache(app)
app.cache = cache

# 初始化 Celery
celery = make_celery(app)

# 初始化数据库
init_db(app)

setup_routes(app)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)