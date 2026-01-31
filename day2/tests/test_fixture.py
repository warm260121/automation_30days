# conftest.py
"""共享的测试固件"""
import pytest
import tempfile
import os

@pytest.fixture
def setup_teardown_example():
    """setup/teardown示例"""
    # Setup 阶段
    print("\n--- 测试开始 ---")
    temp_dir = tempfile.mkdtemp()
    yield temp_dir  # 将fixture的值传递给测试函数
    # Teardown 阶段
    print(f"--- 清理临时目录: {temp_dir} ---")
    os.rmdir(temp_dir)

@pytest.fixture
def sample_data():
    """提供测试数据"""
    return {
        "user": "test_user",
        "email": "test@example.com",
        "age": 25,
        "active": True
    }

@pytest.fixture(scope="session")
def database_connection():
    """会话级别的fixture（只执行一次）"""
    print("\n=== 建立数据库连接 ===")
    # 模拟数据库连接
    connection = {"connected": True, "database": "test_db"}
    yield connection
    print("=== 关闭数据库连接 ===")

# tests/test_fixtures.py
"""测试固件使用示例"""

def test_with_fixture(setup_teardown_example, sample_data):
    """使用多个fixture"""
    temp_dir = setup_teardown_example
    
    # 验证fixture返回值
    assert os.path.exists(temp_dir)
    assert sample_data["user"] == "test_user"
    
    # 在临时目录创建文件
    temp_file = os.path.join(temp_dir, "test.txt")
    with open(temp_file, "w") as f:
        f.write("test content")
    
    assert os.path.exists(temp_file)

def test_session_fixture(database_connection):
    """使用会话级别的fixture"""
    assert database_connection["connected"] is True
    assert database_connection["database"] == "test_db"