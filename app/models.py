"""
数据库模型定义
包含用户模型和文章模型
"""
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager


class User(UserMixin, db.Model):
    """
    用户模型

    属性:
        id: 主键
        username: 用户名（纯数字账号）
        password_hash: 密码哈希值
        posts: 用户发布的文章
        created_at: 创建时间
    """
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # 关联文章
    posts = db.relationship('Post', backref='author', lazy='dynamic',
                            cascade='all, delete-orphan')

    def set_password(self, password):
        """设置密码（自动加密）"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """验证密码"""
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class Post(db.Model):
    """
    文章模型

    属性:
        id: 主键
        title: 文章标题
        content: 文章内容
        created_at: 创建时间
        updated_at: 更新时间
        user_id: 作者ID
    """
    __tablename__ = 'posts'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow,
                           onupdate=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'),
                        nullable=False)

    def __repr__(self):
        return f'<Post {self.title}>'

    @property
    def summary(self):
        """返回文章摘要（前100字符）"""
        if len(self.content) > 100:
            return self.content[:100] + '...'
        return self.content


@login_manager.user_loader
def load_user(user_id):
    """
    Flask-Login用户加载回调函数
    根据用户ID加载用户对象
    """
    return User.query.get(int(user_id))
