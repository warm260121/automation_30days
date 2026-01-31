# tests/test_parameterization.py
"""参数化测试示例"""
import pytest

# 示例1：基本参数化
@pytest.mark.parametrize("input1,input2,expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
    (100, 200, 300)
])
def test_addition_parametrized(input1, input2, expected):
    """参数化的加法测试"""
    assert input1 + input2 == expected

# 示例2：字符串操作参数化
@pytest.mark.parametrize("text,substring,expected", [
    ("hello world", "world", True),
    ("python test", "java", False),
    ("", "test", False),
    ("UPPERCASE", "upper", True),  # 测试大小写敏感
])
def test_string_contains(text, substring, expected):
    """测试字符串包含"""
    actual = substring.lower() in text.lower()
    assert actual == expected

# 示例3：组合参数化
@pytest.mark.parametrize("x", [1, 2, 3])
@pytest.mark.parametrize("y", [10, 20, 30])
def test_multiplication(x, y):
    """组合参数化测试"""
    assert x * y == y * x  # 乘法交换律