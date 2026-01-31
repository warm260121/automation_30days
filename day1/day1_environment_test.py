# day1_environment_test.py
import time #导入Python标准库的time模块，提供相关的函数如sleep（），可以控制操作间隔模拟用户行为。
from selenium import webdriver #从selenium库导入webdriver模块，
# 它是selenium的核心组件，用于控制浏览器，webdriver.Chrome()用于创建Chrome浏览器实例
from selenium.webdriver.chrome.service import Service#导入Chrome浏览器的服务类，用于管理ChromeDriver的生命周期和配置
from webdriver_manager.chrome import ChromeDriverManager#导入ChromeDriver管理器，自动下载、安装、管理ChromeDriver版本
#无需手动下载和配置ChromeDriver的路径

def test_first_script():
    """验证环境配置"""
    # 自动下载并安装ChromeDriver
    service = Service(ChromeDriverManager().install()) #自动检测并匹配下载匹配的ChromeDriver版本，
    # 创建服务对象，管理浏览器驱动进程，这步为了实现避免手动下载和版本不匹配的问题
    driver = webdriver.Chrome(service=service)#创建浏览器实例，指定前面创建的服务对象，实现启动一个新的Chrome浏览器窗口
    
    try:   #对应后面的except和finally的组合用法构成完整的异常处理结构
        driver.get("https://www.google.com")#访问指定网页，get是方法。
        title = driver.title#driver.title返回当前页面的标题
        print(f"✅ 浏览器成功打开，页面标题: {title}")#验证前面获取到的页面标题的结果
        
        # 截图保存
        driver.save_screenshot("day1_screenshot.png")#方法，为保存当前页面的截图，参数是文件名或绝对路径，保存PNG
        # 用来验证页面进入的正确性
        print("📸 截图已保存")#反馈截图操作完成
        
        # 验证页面元素
        search_box = driver.find_element("name", "q")#find_element()是查找单个页面元素的方法，第一个参数是表示用name属性来查找，值为q
        search_box.send_keys("自动化测试")#向输入框发送键盘输入，模拟用户输入行为
        print("🔍 成功定位搜索框并输入文本")#记录关键操作的状态
        
    except Exception as e:
        print(f"❌ 出现错误: {e}")#捕获所有类型的异常，Exception:所有异常的基类，将异常的对象赋值给变量e
    finally:
        time.sleep(2)#finally是无论是否发生异常，都会执行的代码块，资源清理操作，关闭浏览器，此前看到过用夹具来完成打开和关闭的操作
        driver.quit()
        print("✅ 测试完成，浏览器已关闭")#打印错误信息，但不中断程序

if __name__ == "__main__":#__name__是Python的特殊变量，__main__表示当前脚本是主程序，作用是当直接运行此脚本时执行测试函数
    test_first_script()#好处是可被导入时才执行， 而不是自动执行