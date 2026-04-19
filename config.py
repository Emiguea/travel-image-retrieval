import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///history.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER') or 'uploads'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    MODEL_PATH = os.environ.get('MODEL_PATH') or 'models'
    VECTOR_DB_PATH = os.environ.get('VECTOR_DB_PATH') or 'vector_db'
    CACHE_TYPE = 'simple'  # 简单缓存，生产环境可使用 Redis
    CACHE_DEFAULT_TIMEOUT = 300  # 缓存默认过期时间（秒）