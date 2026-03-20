# TechBlog - 科技博客系统

一个基于 Flask 的现代化博客系统，具有科技感的UI设计，支持用户注册、登录、文章发布和图片验证码功能。

## 功能特性

- 🔐 **用户认证**：纯数字账号注册，强密码校验
- 🖼️ **图片验证码**：动态生成的验证码，防止机器人注册
- 📝 **文章管理**：发布、编辑、删除文章
- 🎨 **科技感UI**：现代化玻璃态设计，动态粒子背景
- 📱 **响应式设计**：完美适配各种设备

## 技术栈

| 类别 | 技术选型 | 版本 |
|------|----------|------|
| 后端框架 | Flask | 2.3.3 |
| 数据库 | SQLite + Flask-SQLAlchemy | 3.1.1 |
| 用户认证 | Flask-Login | 0.6.2 |
| 表单验证 | Flask-WTF + WTForms | 1.1.1 / 3.0.1 |
| 密码加密 | Werkzeug | 2.3.7 |
| 验证码生成 | Pillow | 10.0.1 |
| 前端样式 | Bootstrap 5 | 5.3.0 |

## 项目结构

```
myblog/
├── app/
│   ├── __init__.py          # 应用工厂
│   ├── models.py            # 数据库模型
│   ├── forms.py             # 表单验证
│   ├── routes.py            # 路由视图
│   ├── utils.py             # 工具函数
│   ├── templates/           # 模板文件
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── new_post.html
│   │   ├── post.html
│   │   ├── user.html
│   │   └── errors/
│   │       ├── 404.html
│   │       ├── 403.html
│   │       └── 500.html
│   └── static/              # 静态资源
│       ├── css/style.css
│       └── js/main.js
├── instance/                # 数据库文件
├── config.py                # 配置文件
├── requirements.txt         # 依赖列表
├── run.py                   # 启动入口
└── README.md               # 项目说明
```

## 快速开始

### 方法一：PyCharm 部署

#### 1. 克隆项目

```bash
# 如果从GitHub克隆
git clone https://github.com/your-username/myblog.git
cd myblog
```

或直接将项目文件夹复制到本地。

#### 2. 在 PyCharm 中打开项目

1. 打开 PyCharm
2. 选择 `File` → `Open`
3. 选择 `myblog` 文件夹

#### 3. 配置 Python 解释器

1. 打开 `File` → `Settings` (Windows/Linux) 或 `PyCharm` → `Preferences` (macOS)
2. 进入 `Project: myblog` → `Python Interpreter`
3. 点击齿轮图标 → `Add...`
4. 选择 `Virtualenv Environment` → `New environment`
5. 点击 `OK` 创建虚拟环境

#### 4. 安装依赖

在 PyCharm 终端中执行：

```bash
pip install -r requirements.txt
```

#### 5. 运行项目

**方式一：直接运行**
- 右键点击 `run.py`
- 选择 `Run 'run'`

**方式二：终端运行**
```bash
python run.py
```

#### 6. 访问应用

打开浏览器访问：http://127.0.0.1:5000

### 方法二：命令行部署

```bash
# 1. 进入项目目录
cd myblog

# 2. 创建虚拟环境
python -m venv venv

# 3. 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# 4. 安装依赖
pip install -r requirements.txt

# 5. 运行项目
python run.py
```

## 功能验证

### 1. 用户注册

1. 访问 http://127.0.0.1:5000/register
2. 输入纯数字账号（4-20位）
3. 输入符合要求的密码（≥8位，包含字母和数字）
4. 输入图片验证码
5. 点击注册

**账号规则：**
- 只能由数字组成
- 长度 4-20 位

**密码规则：**
- 长度至少 8 位
- 必须包含字母
- 必须包含数字

### 2. 用户登录

1. 访问 http://127.0.0.1:5000/login
2. 输入注册的数字账号和密码
3. 点击登录

### 3. 发布文章

1. 登录后点击导航栏"写文章"
2. 输入文章标题和内容
3. 点击"发布文章"

### 4. 验证码功能

- 注册页面自动生成验证码
- 点击验证码图片可刷新
- 点击刷新按钮可更换验证码

## 部署到 GitHub

### 1. 初始化 Git 仓库

```bash
cd myblog
git init
```

### 2. 创建 .gitignore 文件

```bash
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
ENV/

# Flask
instance/
*.db

# IDE
.idea/
.vscode/
*.swp
*.swo

# 环境变量
.env
```

### 3. 提交代码

```bash
git add .
git commit -m "Initial commit: Flask blog system"
```

### 4. 连接远程仓库

```bash
# 在GitHub创建新仓库后
git remote add origin https://github.com/your-username/myblog.git
git branch -M main
git push -u origin main
```

## 生产环境部署

### 使用 Gunicorn

```bash
# 安装 Gunicorn
pip install gunicorn

# 运行
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

### 环境变量配置

创建 `.env` 文件：

```env
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///instance/blog.db
```

## 常见问题

### Q: 数据库在哪里？
A: SQLite 数据库文件位于 `instance/blog.db`，首次运行时自动创建。

### Q: 忘记密码怎么办？
A: 目前系统没有密码找回功能，可以删除数据库文件重新注册。

### Q: 如何修改端口？
A: 编辑 `run.py` 文件中的 `port=5000` 参数。

### Q: 验证码看不清？
A: 点击验证码图片或刷新按钮即可更换新的验证码。

## 许可证

MIT License

## 联系方式

如有问题，请提交 Issue 或 Pull Request。
