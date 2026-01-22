# tests/test_first_automation.py
"""第一个自动化测试脚本"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_open_browser():
    """测试打开浏览器并访问网页"""
    print("🚀 启动浏览器...")
    
    # 创建 Chrome 选项
    options = webdriver.ChromeOptions()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--start-maximized')
    
    # 初始化浏览器驱动
    driver = webdriver.Chrome(options=options)
    
    try:
        # 访问测试网站
        test_url = "https://the-internet.herokuapp.com/"
        print(f"🌐 访问: {test_url}")
        driver.get(test_url)
        
        # 验证页面标题
        expected_title = "The Internet"
        actual_title = driver.title
        print(f"📄 页面标题: {actual_title}")
        
        assert expected_title in actual_title, f"标题不匹配: {actual_title}"
        print("✅ 页面标题验证通过")
        
        # 等待页面加载并查找元素
        wait = WebDriverWait(driver, 10)
        
        # 查找页面上的链接
        links = driver.find_elements(By.TAG_NAME, "a")
        print(f"🔗 找到 {len(links)} 个链接")
        
        # 点击第一个链接（A/B Testing）
        if len(links) > 0:
            first_link = links[0]
            link_text = first_link.text
            print(f"🖱️ 点击链接: {link_text}")
            first_link.click()
            
            # 等待新页面加载
            time.sleep(2)
            print(f"📄 新页面标题: {driver.title}")
            
            # 返回首页
            driver.back()
            print("↩️ 返回首页")
        
        # 截图保存
        screenshot_path = "reports/first_test_screenshot.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 截图已保存: {screenshot_path}")
        
        print("🎉 第一个自动化测试完成！")
        
    finally:
        # 关闭浏览器
        print("🛑 关闭浏览器")
        driver.quit()

def test_playwright_example():
    """使用 Playwright 进行测试"""
    try:
        from playwright.sync_api import sync_playwright
        
        print("🚀 启动 Playwright...")
        
        with sync_playwright() as p:
            # 启动浏览器
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            
            # 访问页面
            page.goto("https://example.com")
            
            # 获取页面标题
            title = page.title()
            print(f"📄 Playwright 页面标题: {title}")
            
            # 截图
            page.screenshot(path="reports/playwright_screenshot.png")
            print("📸 Playwright 截图已保存")
            
            # 关闭浏览器
            browser.close()
            
        print("✅ Playwright 测试通过")
        
    except ImportError:
        print("⚠️ Playwright 未安装，跳过测试")

if __name__ == "__main__":
    # 直接运行测试
    print("开始运行第一个自动化测试...")
    try:
        test_open_browser()
        test_playwright_example()
        print("\n🎊 所有测试完成！环境配置成功。")
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        raise