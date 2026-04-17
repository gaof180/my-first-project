from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

# 创建测试前置
@pytest.fixture(scope="module")
def driver():
    # 初始化Chrome浏览器（确保已安装Chrome和对应版本ChromeDriver）
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    yield driver # 把 driver交给测试函数使用
    driver.quit()

def test_ai_chat_ui(driver):
    # 示例：打开AI产品页面，测试对话功能（替换为你要测试的AI产品地址）
    driver.get("https://chat.deepseek.com/")
    # 验证页面标题
    assert "DeepSeek" in driver.title
    print("AI产品UI测试通过！")



