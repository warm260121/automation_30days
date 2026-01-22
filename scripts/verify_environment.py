# scripts/verify_environment.py
"""验证所有环境是否配置正确"""

import sys
import subprocess
import platform

def print_section(title):
    """打印章节标题"""
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)

def check_python():
    """检查Python版本"""
    print_section("Python 环境检查")
    print(f"Python 版本: {sys.version}")
    print(f"Python 路径: {sys.executable}")
    
    # 检查版本是否满足要求
    version_info = sys.version_info
    if version_info.major == 3 and version_info.minor >= 8:
        print("✅ Python 版本符合要求 (3.8+)")
        return True
    else:
        print("❌ Python 版本过低，请安装 Python 3.8+")
        return False

def check_packages():
    """检查必要包是否安装"""
    print_section("Python 包检查")
    
    required_packages = [
        ('selenium', '4.15.0'),
        ('pytest', '7.4.0'),
        ('playwright', '1.40.0'),
        ('requests', '2.31.0'),
    ]
    
    all_installed = True
    for package, min_version in required_packages:
        try:
            module = __import__(package)
            version = getattr(module, '__version__', '未知')
            print(f"✅ {package:20} 已安装 (版本: {version})")
        except ImportError:
            print(f"❌ {package:20} 未安装")
            all_installed = False
    
    return all_installed

def check_browsers():
    """检查浏览器驱动"""
    print_section("浏览器驱动检查")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        
        print("正在检查 Chrome 驱动...")
        driver_path = ChromeDriverManager().install()
        print(f"✅ Chrome 驱动路径: {driver_path}")
        
        return True
    except Exception as e:
        print(f"❌ 浏览器驱动检查失败: {e}")
        return False

def check_system_info():
    """检查系统信息"""
    print_section("系统信息")
    print(f"操作系统: {platform.system()} {platform.release()}")
    print(f"系统版本: {platform.version()}")
    print(f"处理器: {platform.processor()}")
    print(f"Python 架构: {platform.architecture()[0]}")

def run_validation():
    """运行所有验证"""
    print("🔍 开始环境验证...")
    
    checks = [
        check_python,
        check_system_info,
        check_packages,
        check_browsers,
    ]
    
    results = []
    for check in checks:
        try:
            result = check()
            results.append(result)
        except Exception as e:
            print(f"验证过程中出错: {e}")
            results.append(False)
    
    # 总结
    print_section("验证结果总结")
    if all(results):
        print("🎉 所有环境检查通过！可以开始自动化测试学习。")
        return True
    else:
        print("⚠️  部分环境检查未通过，请根据上述提示修复问题。")
        print("常见解决方案：")
        print("1. 重新安装 Python 并勾选 'Add to PATH'")
        print("2. 运行: pip install -r requirements.txt")
        print("3. 下载 Chrome 驱动: https://chromedriver.chromium.org/")
        return False

if __name__ == "__main__":
    success = run_validation()
    sys.exit(0 if success else 1)