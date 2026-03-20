"""
Flask应用工厂模块
负责创建和配置Flask应用实例
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from config import config

# 初始化扩展（但不绑定app）
db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

# 配置登录管理器
login_manager.login_view = 'main.login'
login_manager.login_message = '请先登录后再访问此页面'
login_manager.login_message_category = 'warning'


def create_app(config_name='default'):
    """
    应用工厂函数

    Args:
        config_name: 配置名称（development/production/testing）

    Returns:
        Flask应用实例
    """
    # 创建Flask应用
    app = Flask(__name__,
                template_folder='templates',
                static_folder='static')

    # 加载配置
    app.config.from_object(config[config_name])

    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    # 注册蓝图
    from app.routes import main_bp
    app.register_blueprint(main_bp)

    # 确保数据库表存在
    with app.app_context():
        db.create_all()

    return app
