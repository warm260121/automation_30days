# tests/test_basic_assertions.py
"""基础断言测试示例"""

def test_addition():
    """测试加法"""
    assert 1 + 1 == 2

def test_string_operations():
    """测试字符串操作"""
    text = "hello pytest"
    assert "pytest" in text
    assert text.startswith("hello")
    assert text.endswith("pytest")
    assert len(text) == 12

def test_list_operations():
    """测试列表操作"""
    numbers = [1, 2, 3, 4, 5]
    assert len(numbers) == 5
    assert 3 in numbers
    assert numbers[0] == 1
    assert numbers[-1] == 5