"""
表单类定义
包含注册、登录、文章发布等表单及自定义验证器
"""
import re
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError
from app.models import User


def only_digits(form, field):
    """
    自定义验证器：账号只能由数字组成

    Args:
        form: 表单实例
        field: 字段实例

    Raises:
        ValidationError: 当字段包含非数字字符时
    """
    if not field.data.isdigit():
        raise ValidationError('账号只能由数字组成')


def password_complexity(form, field):
    """
    自定义验证器：密码复杂度检查
    要求：长度≥8位，同时包含字母和数字

    Args:
        form: 表单实例
        field: 字段实例

    Raises:
        ValidationError: 当密码不符合复杂度要求时
    """
    pwd = field.data

    # 检查长度
    if len(pwd) < 8:
        raise ValidationError('密码长度至少为8位')

    # 检查是否包含字母
    if not re.search(r'[A-Za-z]', pwd):
        raise ValidationError('密码必须包含字母')

    # 检查是否包含数字
    if not re.search(r'\d', pwd):
        raise ValidationError('密码必须包含数字')


class RegistrationForm(FlaskForm):
    """
    用户注册表单

    字段:
        username: 账号（纯数字）
        password: 密码
        password2: 确认密码
        captcha: 验证码
        submit: 提交按钮
    """
    username = StringField(
        '账号',
        validators=[
            DataRequired(message='请输入账号'),
            Length(min=4, max=20, message='账号长度应在4-20位之间'),
            only_digits
        ],
        render_kw={
            'placeholder': '请输入纯数字账号（4-20位）',
            'class': 'form-control'
        }
    )

    password = PasswordField(
        '密码',
        validators=[
            DataRequired(message='请输入密码'),
            password_complexity
        ],
        render_kw={
            'placeholder': '至少8位，需包含字母和数字',
            'class': 'form-control'
        }
    )

    password2 = PasswordField(
        '确认密码',
        validators=[
            DataRequired(message='请确认密码'),
            EqualTo('password', message='两次输入的密码不一致')
        ],
        render_kw={
            'placeholder': '请再次输入密码',
            'class': 'form-control'
        }
    )

    captcha = StringField(
        '验证码',
        validators=[
            DataRequired(message='请输入验证码'),
            Length(min=4, max=4, message='验证码为4位')
        ],
        render_kw={
            'placeholder': '请输入图片中的验证码',
            'class': 'form-control',
            'maxlength': '4'
        }
    )

    submit = SubmitField(
        '注册',
        render_kw={'class': 'btn btn-primary btn-lg w-100'}
    )

    def validate_username(self, field):
        """验证用户名是否已存在"""
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('该账号已被注册，请更换')


class LoginForm(FlaskForm):
    """
    用户登录表单

    字段:
        username: 账号
        password: 密码
        submit: 提交按钮
    """
    username = StringField(
        '账号',
        validators=[DataRequired(message='请输入账号')],
        render_kw={
            'placeholder': '请输入您的数字账号',
            'class': 'form-control'
        }
    )

    password = PasswordField(
        '密码',
        validators=[DataRequired(message='请输入密码')],
        render_kw={
            'placeholder': '请输入密码',
            'class': 'form-control'
        }
    )

    submit = SubmitField(
        '登录',
        render_kw={'class': 'btn btn-primary btn-lg w-100'}
    )


class PostForm(FlaskForm):
    """
    文章发布表单

    字段:
        title: 文章标题
        content: 文章内容
        submit: 提交按钮
    """
    title = StringField(
        '标题',
        validators=[
            DataRequired(message='请输入文章标题'),
            Length(max=100, message='标题不能超过100个字符')
        ],
        render_kw={
            'placeholder': '请输入文章标题',
            'class': 'form-control'
        }
    )

    content = TextAreaField(
        '内容',
        validators=[DataRequired(message='请输入文章内容')],
        render_kw={
            'placeholder': '请输入文章内容...',
            'class': 'form-control',
            'rows': '10'
        }
    )

    submit = SubmitField(
        '发布文章',
        render_kw={'class': 'btn btn-primary btn-lg'}
    )


class EditProfileForm(FlaskForm):
    """
    修改密码表单
    """
    old_password = PasswordField(
        '原密码',
        validators=[DataRequired(message='请输入原密码')],
        render_kw={
            'placeholder': '请输入原密码',
            'class': 'form-control'
        }
    )

    new_password = PasswordField(
        '新密码',
        validators=[
            DataRequired(message='请输入新密码'),
            password_complexity
        ],
        render_kw={
            'placeholder': '至少8位，需包含字母和数字',
            'class': 'form-control'
        }
    )

    confirm_password = PasswordField(
        '确认新密码',
        validators=[
            DataRequired(message='请确认新密码'),
            EqualTo('new_password', message='两次输入的密码不一致')
        ],
        render_kw={
            'placeholder': '请再次输入新密码',
            'class': 'form-control'
        }
    )

    submit = SubmitField(
        '修改密码',
        render_kw={'class': 'btn btn-primary'}
    )
