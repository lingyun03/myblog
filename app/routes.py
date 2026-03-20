"""
路由与视图函数模块
处理所有HTTP请求和页面渲染
"""
from flask import Blueprint, render_template, redirect, url_for, flash, \
    session, send_file, request, abort
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User, Post
from app.forms import RegistrationForm, LoginForm, PostForm
from app.utils import generate_captcha_text, generate_captcha_image

# 创建蓝图
main_bp = Blueprint('main', __name__)


# ==================== 首页路由 ====================

@main_bp.route('/')
def index():
    """首页 - 显示文章列表"""
    page = request.args.get('page', 1, type=int)
    per_page = 10

    # 分页查询文章（按创建时间倒序）
    pagination = Post.query.order_by(Post.created_at.desc()) \
        .paginate(page=page, per_page=per_page, error_out=False)

    posts = pagination.items

    return render_template('index.html',
                           posts=posts,
                           pagination=pagination)


# ==================== 用户认证路由 ====================

@main_bp.route('/register', methods=['GET', 'POST'])
def register():
    """用户注册"""
    # 已登录用户重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = RegistrationForm()

    if form.validate_on_submit():
        # 验证码校验
        captcha_text = session.get('captcha_text', '')
        if form.captcha.data.upper() != captcha_text.upper():
            flash('验证码错误，请重新输入', 'danger')
            # 生成新验证码
            session['captcha_text'] = generate_captcha_text()
            return redirect(url_for('main.register'))

        # 创建用户
        user = User(username=form.username.data)
        user.set_password(form.password.data)

        try:
            db.session.add(user)
            db.session.commit()
            session.pop('captcha_text', None)
            flash('注册成功！请登录您的账号', 'success')
            return redirect(url_for('main.login'))
        except Exception as e:
            db.session.rollback()
            flash('注册失败，请稍后重试', 'danger')

    # 生成新验证码（GET请求或表单验证失败时）
    if request.method == 'GET' or not form.validate_on_submit():
        session['captcha_text'] = generate_captcha_text()

    return render_template('register.html', form=form)


@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录"""
    # 已登录用户重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = LoginForm()

    if form.validate_on_submit():
        # 查找用户
        user = User.query.filter_by(username=form.username.data).first()

        # 验证用户和密码
        if user is None or not user.check_password(form.password.data):
            flash('账号或密码错误', 'danger')
            return redirect(url_for('main.login'))

        # 登录用户
        login_user(user, remember=True)
        flash(f'欢迎回来，{user.username}！', 'success')

        # 重定向到之前访问的页面
        next_page = request.args.get('next')
        return redirect(next_page or url_for('main.index'))

    return render_template('login.html', form=form)


@main_bp.route('/logout')
@login_required
def logout():
    """用户登出"""
    logout_user()
    flash('您已成功退出登录', 'info')
    return redirect(url_for('main.index'))


# ==================== 验证码路由 ====================

@main_bp.route('/captcha')
def captcha():
    """生成验证码图片"""
    # 获取或生成验证码文本
    captcha_text = session.get('captcha_text')
    if not captcha_text:
        captcha_text = generate_captcha_text()
        session['captcha_text'] = captcha_text

    # 生成验证码图片
    img = generate_captcha_image(captcha_text)

    return send_file(img, mimetype='image/png')


@main_bp.route('/refresh_captcha')
def refresh_captcha():
    """刷新验证码"""
    captcha_text = generate_captcha_text()
    session['captcha_text'] = captcha_text
    img = generate_captcha_image(captcha_text)
    return send_file(img, mimetype='image/png')


# ==================== 文章路由 ====================

@main_bp.route('/post/new', methods=['GET', 'POST'])
@login_required
def new_post():
    """发布新文章"""
    form = PostForm()

    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            author=current_user
        )

        try:
            db.session.add(post)
            db.session.commit()
            flash('文章发布成功！', 'success')
            return redirect(url_for('main.post_detail', post_id=post.id))
        except Exception as e:
            db.session.rollback()
            flash('文章发布失败，请稍后重试', 'danger')

    return render_template('new_post.html', form=form)


@main_bp.route('/post/<int:post_id>')
def post_detail(post_id):
    """文章详情页"""
    post = Post.query.get_or_404(post_id)
    return render_template('post.html', post=post)


@main_bp.route('/post/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_post(post_id):
    """编辑文章"""
    post = Post.query.get_or_404(post_id)

    # 检查权限
    if post.author != current_user:
        abort(403)

    form = PostForm()

    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data

        try:
            db.session.commit()
            flash('文章更新成功！', 'success')
            return redirect(url_for('main.post_detail', post_id=post.id))
        except Exception as e:
            db.session.rollback()
            flash('文章更新失败，请稍后重试', 'danger')

    # 填充表单
    if request.method == 'GET':
        form.title.data = post.title
        form.content.data = post.content

    return render_template('new_post.html', form=form, post=post)


@main_bp.route('/post/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_post(post_id):
    """删除文章"""
    post = Post.query.get_or_404(post_id)

    # 检查权限
    if post.author != current_user:
        abort(403)

    try:
        db.session.delete(post)
        db.session.commit()
        flash('文章已删除', 'info')
    except Exception as e:
        db.session.rollback()
        flash('删除失败，请稍后重试', 'danger')

    return redirect(url_for('main.index'))


# ==================== 用户相关路由 ====================

@main_bp.route('/user/<username>')
def user_profile(username):
    """用户主页"""
    user = User.query.filter_by(username=username).first_or_404()
    page = request.args.get('page', 1, type=int)

    pagination = Post.query.filter_by(author=user) \
        .order_by(Post.created_at.desc()) \
        .paginate(page=page, per_page=10, error_out=False)

    posts = pagination.items

    return render_template('user.html',
                           user=user,
                           posts=posts,
                           pagination=pagination)


# ==================== 错误处理路由 ====================

@main_bp.app_errorhandler(404)
def not_found_error(error):
    """404错误处理"""
    return render_template('errors/404.html'), 404


@main_bp.app_errorhandler(403)
def forbidden_error(error):
    """403错误处理"""
    return render_template('errors/403.html'), 403


@main_bp.app_errorhandler(500)
def internal_error(error):
    """500错误处理"""
    db.session.rollback()
    return render_template('errors/500.html'), 500
