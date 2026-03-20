"""
Flask博客系统启动入口
运行此文件启动开发服务器
"""
import os
import sys

# 解决Windows中文主机名编码问题
import socket
original_getfqdn = socket.getfqdn
socket.getfqdn = lambda *args: 'localhost'

# 确保项目根目录在Python路径中
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 清除可能存在的错误数据库URL环境变量
if 'DATABASE_URL' in os.environ:
    del os.environ['DATABASE_URL']

from app import create_app, db
from app.models import User, Post

# 根据环境变量选择配置，默认为开发环境
config_name = os.environ.get('FLASK_ENV', 'development')
app = create_app(config_name)


@app.shell_context_processor
def make_shell_context():
    """为Flask Shell添加上下文"""
    return {'db': db, 'User': User, 'Post': Post}


@app.cli.command()
def init_db():
    """初始化数据库命令"""
    db.create_all()
    print('数据库初始化完成！')


if __name__ == '__main__':
    # 开发服务器配置
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=True
    )
