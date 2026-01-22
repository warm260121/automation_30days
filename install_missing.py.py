# install_missing.py - 安装所有缺失的包
import subprocess
import sys

def install_packages():
    print("🔧 安装缺失的Python包")
    print("=" * 60)
    
    # 必须安装的包
    required_packages = [
        "selenium==4.15.0",
        "pytest==7.4.0", 
        "requests==2.31.0",
        "webdriver-manager==4.0.1",
        "pytest-html==4.1.1",
        "pandas==2.1.4",
        "openpyxl==3.1.2",
        "allure-pytest==2.13.2",
        "pytest-xdist==3.5.0"
    ]
    
    print("📦 将安装以下包:")
    for pkg in required_packages:
        print(f"  • {pkg}")
    
    print("\n🚀 开始安装...")
    print("-" * 40)
    
    success = []
    failed = []
    
    for package in required_packages:
        try:
            print(f"正在安装: {package}")
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", package],
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.returncode == 0:
                success.append(package)
                print(f"✅ {package} 安装成功")
            else:
                failed.append(package)
                print(f"❌ {package} 安装失败: {result.stderr[:100]}")
                
        except subprocess.TimeoutExpired:
            failed.append(package)
            print(f"⏰ {package} 安装超时")
        except Exception as e:
            failed.append(package)
            print(f"⚠️  {package} 安装异常: {e}")
    
    print("-" * 40)
    print(f"\n📊 安装结果:")
    print(f"✅ 成功: {len(success)} 个包")
    print(f"❌ 失败: {len(failed)} 个包")
    
    if failed:
        print("\n📋 失败的包:")
        for pkg in failed:
            print(f"  - {pkg}")
        
        print("\n💡 解决方案:")
        print("1. 检查网络连接")
        print("2. 使用国内镜像源:")
        print("   pip install 包名 -i https://pypi.tuna.tsinghua.edu.cn/simple")
    
    print("\n" + "=" * 60)
    print("🎉 安装完成！重新运行验证脚本检查效果。")

if __name__ == "__main__":
    install_packages()