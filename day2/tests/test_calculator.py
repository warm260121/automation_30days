from calculator import Calculator
import pytest
@pytest.fixture
def init_cal():
    return Calculator()

class TestCalculator:
    """测试计算器的类"""
    def test_addition(self,init_cal):#此处将init_cal这个函数的返回值传入test——addition作为一个实参，后续直接用这个计算器类.函数来表达Dog.sit的意思。类的方法
        assert init_cal.add(1, 98)== 99 #测试正数相加
        assert pytest.approx(init_cal.add(1.01,2.02))== 3.03 #约等于的方式，不然会不过
        assert init_cal.add(-1,-98)== -99 #测试负数相加

    @pytest.mark.parametrize("a,b,result",[(1,2,-1),(2,2,0),(-1,-5,4)])#参数化给入3组测试数据

    def test_subtract(self,init_cal, a, b, result):
        """用参数化测试减法"""
        assert init_cal.subtract(a,b)== result
    def test_multiply(self,init_cal):
        assert init_cal.multiply(1.5,30)==45
    def test_divide(self,init_cal):
        assert init_cal.divide(6,3)==2
        assert init_cal.divide(-6,-2)==3

        #测试除以零的异常
        with pytest.raises(ValueError,match="Cannot divide by zero"):
            #测试对象函数中写的抛出异常字符，这里只是做match校验
            init_cal.divide(10,0)
    def add_to_memory(self,init_cal):
        m = init_cal.add_to_memory(10)
        assert init_cal.add_to_memory(record_1)==15 #再看看
        
