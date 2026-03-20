"""
Flask博客系统配置文件
包含数据库连接、密钥等核心配置
"""
import os

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    """应用配置类"""
    # 密钥配置（生产环境应使用环境变量）
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'flask-blog-secret-key-2024'

    # 数据库配置 - SQLite
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
                              'sqlite:///' + os.path.join(basedir, 'instance', 'blog.db')

    # 关闭SQLAlchemy事件系统（节省内存）
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # 数据库自动提交
    SQLALCHEMY_COMMIT_ON_TEARDOWN = True

    # 会话配置
    PERMANENT_SESSION_LIFETIME = 3600  # 会话有效期1小时

    # 文件上传配置
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 最大上传16MB

    # 分页配置
    POSTS_PER_PAGE = 10


class DevelopmentConfig(Config):
    """开发环境配置"""
    DEBUG = True
    SQLALCHEMY_ECHO = True  # 打印SQL语句


class ProductionConfig(Config):
    """生产环境配置"""
    DEBUG = False

    # 生产环境应使用环境变量设置密钥
    @property
    def SECRET_KEY(self):
        key = os.environ.get('SECRET_KEY')
        if not key:
            raise ValueError('生产环境必须设置SECRET_KEY环境变量')
        return key


class TestingConfig(Config):
    """测试环境配置"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


# 配置映射
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
