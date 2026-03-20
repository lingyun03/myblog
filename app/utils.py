"""
验证码生成工具模块
使用Pillow库动态生成图片验证码
"""
import random
import string
import io
from PIL import Image, ImageDraw, ImageFont, ImageFilter


def generate_captcha_text(length=4):
    """
    生成随机验证码文本

    Args:
        length: 验证码长度，默认4位

    Returns:
        str: 随机验证码字符串（大写字母+数字）
    """
    # 排除容易混淆的字符：0O1lI
    chars = string.ascii_uppercase.replace('O', '').replace('I', '') + \
            string.digits.replace('0', '').replace('1', '')
    return ''.join(random.choices(chars, k=length))


def generate_captcha_image(text, width=150, height=50):
    """
    生成验证码图片

    Args:
        text: 验证码文本
        width: 图片宽度
        height: 图片高度

    Returns:
        BytesIO: 图片字节流
    """
    # 创建图片对象
    image = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(image)

    # 尝试加载字体，失败则使用默认字体
    try:
        # 尝试加载系统字体
        font_paths = [
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
            '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf',
            'C:\\Windows\\Fonts\\Arial.ttf',
            '/System/Library/Fonts/Helvetica.ttc',
        ]
        font = None
        for font_path in font_paths:
            try:
                font = ImageFont.truetype(font_path, 36)
                break
            except:
                continue
        if font is None:
            font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()

    # 绘制背景噪点
    for _ in range(random.randint(100, 200)):
        x = random.randint(0, width)
        y = random.randint(0, height)
        draw.point((x, y), fill=(random.randint(150, 255),
                                 random.randint(150, 255),
                                 random.randint(150, 255)))

    # 绘制干扰线
    for _ in range(random.randint(3, 6)):
        x1 = random.randint(0, width)
        y1 = random.randint(0, height)
        x2 = random.randint(0, width)
        y2 = random.randint(0, height)
        draw.line((x1, y1, x2, y2),
                  fill=(random.randint(100, 200),
                        random.randint(100, 200),
                        random.randint(100, 200)),
                  width=1)

    # 绘制验证码文字
    char_width = width // len(text)
    for i, char in enumerate(text):
        # 随机颜色（深色）
        color = (random.randint(0, 100),
                 random.randint(0, 100),
                 random.randint(0, 100))

        # 随机位置偏移
        x = char_width * i + random.randint(5, 15)
        y = random.randint(5, 15)

        # 随机旋转角度（通过位置偏移模拟）
        draw.text((x, y), char, font=font, fill=color)

    # 应用模糊滤镜
    image = image.filter(ImageFilter.SMOOTH)

    # 保存到字节流
    img_io = io.BytesIO()
    image.save(img_io, 'PNG')
    img_io.seek(0)

    return img_io


def get_random_color():
    """获取随机颜色"""
    return (random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255))


def get_random_light_color():
    """获取随机浅色"""
    return (random.randint(180, 255),
            random.randint(180, 255),
            random.randint(180, 255))


def get_random_dark_color():
    """获取随机深色"""
    return (random.randint(0, 120),
            random.randint(0, 120),
            random.randint(0, 120))