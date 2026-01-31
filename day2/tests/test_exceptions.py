import pytest

def test_exceptions():
    """测试异常"""
    # 测试会抛出ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        1 / 0
    
    # 测试特定异常消息
    with pytest.raises(ValueError, match="invalid literal"):
        int("not a number")

def test_float_comparison():
    """测试浮点数比较"""
    # 使用近似相等断言
    result = 0.1 + 0.2
    assert result == pytest.approx(0.3)

    # 指定精度
    assert 3.14159 == pytest.approx(3.14, abs=0.01)