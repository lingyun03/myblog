/**
 * TechBlog - 科技博客系统JavaScript
 * 处理页面交互和动画效果
 */

// DOM加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 初始化粒子背景
    initParticles();

    // 初始化表单验证提示
    initFormValidation();

    // 初始化平滑滚动
    initSmoothScroll();

    // 初始化卡片动画
    initCardAnimations();
});

/**
 * 初始化粒子背景效果
 */
function initParticles() {
    const particlesContainer = document.getElementById('particles');
    if (!particlesContainer) return;

    const particleCount = 50;

    for (let i = 0; i < particleCount; i++) {
        createParticle(particlesContainer);
    }
}

/**
 * 创建单个粒子
 */
function createParticle(container) {
    const particle = document.createElement('div');
    particle.className = 'particle';

    // 随机位置
    const x = Math.random() * 100;
    const y = Math.random() * 100;

    // 随机大小
    const size = Math.random() * 3 + 1;

    // 随机动画时长
    const duration = Math.random() * 20 + 10;
    const delay = Math.random() * 5;

    particle.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: ${size}px;
        height: ${size}px;
        background: rgba(0, 212, 255, ${Math.random() * 0.5 + 0.2});
        border-radius: 50%;
        animation: float ${duration}s ease-in-out ${delay}s infinite;
        pointer-events: none;
    `;

    container.appendChild(particle);
}

// 添加浮动动画样式
const style = document.createElement('style');
style.textContent = `
    @keyframes float {
        0%, 100% {
            transform: translate(0, 0) scale(1);
            opacity: 0.5;
        }
        25% {
            transform: translate(10px, -20px) scale(1.2);
            opacity: 0.8;
        }
        50% {
            transform: translate(-10px, -40px) scale(0.8);
            opacity: 0.3;
        }
        75% {
            transform: translate(20px, -20px) scale(1.1);
            opacity: 0.6;
        }
    }
`;
document.head.appendChild(style);

/**
 * 初始化表单验证提示
 */
function initFormValidation() {
    const forms = document.querySelectorAll('form');

    forms.forEach(form => {
        const inputs = form.querySelectorAll('.form-control');

        inputs.forEach(input => {
            // 输入时移除错误状态
            input.addEventListener('input', function() {
                this.classList.remove('is-invalid');
                const errorMsg = this.parentElement.querySelector('.error-message');
                if (errorMsg) {
                    errorMsg.style.display = 'none';
                }
            });

            // 获得焦点时添加发光效果
            input.addEventListener('focus', function() {
                this.parentElement.classList.add('focused');
            });

            input.addEventListener('blur', function() {
                this.parentElement.classList.remove('focused');
            });
        });
    });
}

/**
 * 初始化平滑滚动
 */
function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

/**
 * 初始化卡片动画
 */
function initCardAnimations() {
    const cards = document.querySelectorAll('.glass-card');

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, {
        threshold: 0.1
    });

    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = `all 0.5s ease ${index * 0.1}s`;
        observer.observe(card);
    });
}

/**
 * 刷新验证码
 */
function refreshCaptcha() {
    const captchaImg = document.getElementById('captcha-img');
    if (captchaImg) {
        // 添加刷新动画
        captchaImg.style.transform = 'rotate(360deg)';
        captchaImg.style.transition = 'transform 0.5s ease';

        // 更新图片源
        const timestamp = new Date().getTime();
        captchaImg.src = `/refresh_captcha?${timestamp}`;

        // 重置动画
        setTimeout(() => {
            captchaImg.style.transform = 'rotate(0deg)';
            captchaImg.style.transition = 'none';
        }, 500);
    }
}

/**
 * 切换密码可见性
 */
function togglePassword(fieldId) {
    const field = document.getElementById(fieldId);
    if (!field) return;

    const button = event.currentTarget;
    const icon = button.querySelector('i');

    if (field.type === 'password') {
        field.type = 'text';
        icon.classList.remove('bi-eye');
        icon.classList.add('bi-eye-slash');
    } else {
        field.type = 'password';
        icon.classList.remove('bi-eye-slash');
        icon.classList.add('bi-eye');
    }
}

/**
 * 显示加载动画
 */
function showLoading() {
    const loader = document.createElement('div');
    loader.id = 'page-loader';
    loader.innerHTML = `
        <div class="loader-content">
            <div class="loader-spinner"></div>
            <p>加载中...</p>
        </div>
    `;
    loader.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(10, 14, 23, 0.9);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 9999;
    `;
    document.body.appendChild(loader);
}

/**
 * 隐藏加载动画
 */
function hideLoading() {
    const loader = document.getElementById('page-loader');
    if (loader) {
        loader.remove();
    }
}

/**
 * 显示Toast消息
 */
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `
        <i class="bi bi-${type === 'success' ? 'check-circle' : type === 'error' ? 'x-circle' : 'info-circle'}"></i>
        <span>${message}</span>
    `;

    toast.style.cssText = `
        position: fixed;
        top: 100px;
        right: 20px;
        background: rgba(15, 23, 42, 0.95);
        border: 1px solid ${type === 'success' ? '#10b981' : type === 'error' ? '#ef4444' : '#00d4ff'};
        border-radius: 10px;
        padding: 1rem 1.5rem;
        color: #e2e8f0;
        display: flex;
        align-items: center;
        gap: 0.75rem;
        z-index: 9999;
        animation: slideIn 0.3s ease;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    `;

    document.body.appendChild(toast);

    // 3秒后自动移除
    setTimeout(() => {
        toast.style.animation = 'slideOut 0.3s ease forwards';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// 添加Toast动画样式
const toastStyle = document.createElement('style');
toastStyle.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }

    .loader-spinner {
        width: 50px;
        height: 50px;
        border: 3px solid rgba(0, 212, 255, 0.2);
        border-top-color: #00d4ff;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }

    @keyframes spin {
        to {
            transform: rotate(360deg);
        }
    }

    .loader-content {
        text-align: center;
        color: #e2e8f0;
    }

    .loader-content p {
        margin-top: 1rem;
        font-family: 'Rajdhani', sans-serif;
    }
`;
document.head.appendChild(toastStyle);

/**
 * 确认对话框
 */
function confirmAction(message, callback) {
    const modal = document.createElement('div');
    modal.className = 'confirm-modal';
    modal.innerHTML = `
        <div class="confirm-content glass-card">
            <div class="confirm-icon">
                <i class="bi bi-exclamation-triangle"></i>
            </div>
            <h3>确认操作</h3>
            <p>${message}</p>
            <div class="confirm-buttons">
                <button class="btn btn-outline-secondary" onclick="closeConfirm()">取消</button>
                <button class="btn btn-danger" id="confirmBtn">确认</button>
            </div>
        </div>
    `;

    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.7);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 9999;
    `;

    document.body.appendChild(modal);

    document.getElementById('confirmBtn').addEventListener('click', function() {
        closeConfirm();
        if (callback) callback();
    });
}

function closeConfirm() {
    const modal = document.querySelector('.confirm-modal');
    if (modal) modal.remove();
}

// 导出函数供全局使用
window.refreshCaptcha = refreshCaptcha;
window.togglePassword = togglePassword;
window.showToast = showToast;
window.confirmAction = confirmAction;
window.closeConfirm = closeConfirm;
