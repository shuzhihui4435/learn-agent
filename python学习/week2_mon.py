# 字面量
# 这是注释内容

"""
这是多行注释内容
"""
print(88.23)

# 写一个整数字面量
10
# 写一个浮点数字面量
5.36
# 写一个字符串字面量
"hello world!!"
# 写一个布尔数字面量
True
# 通过print()函数输出
print("hello world!!")
print(10)
print(5.36)
print(True)
# 变量
age = 25
print("我的年龄是",age)
# 一年后的年龄是
age = age + 1
print("一年后的年龄是",age)
weight = 80.5
print("我的体重是",weight)
name = "Tom"
print("我的名字是",name)
print(10*3)
print(type(age))
money = 50
print(
      "我的钱数是",money,"元",
      "购买了冰淇凌花费：",10,"元",
      "购买了可乐花费：",5,"元",
      "余额是：",money-15,"元"
      )
# 数据类型 int float str bool 语法：type(变量名)
print("数据类型")
# 用法一 使用print直接输出类型信息
print(type(22))
print(type(5.36))
# 用法二 通过变量名获取变量类型
print(type(age))
# 用法三 使用变量存储type（）语句中的结果
weight_type = type(weight)
print(weight_type)
# 变量无类型 存储的数据有类型

#数据类型转换
print("数据类型转换")
# 语法：int(x) 将x转化为整数 float(x) 将x转化为浮点数 str(x) 将x转化为字符串 bool(x) 将x转化为bool类型数据
# 数字转化为字符串
str(11)
print(str(11),type(str(11)))
float_str = str(5.36)
print(float_str,type(float_str))
# 字符串转化为数字
num_int = int("10")
print(num_int,type(num_int))
float_str = float("5.32")
print(float,type(float))

#整数转浮点数  
int_float = float(10)
print(int_float,type(int_float))

# 浮点数转整数
float_int = int(5.86)
print(float_int,type(float_int))

# 布尔类型转换
bool(1)
print(bool(1),type(bool(1)))

int(True)
print(int(True),type(int(True)))

# 标识符
# 内容限定 只允许出线 英文 中文 数字 下划线 不可以以数字开头
# 区分大小写
# 不能使用Python关键字
print("标识符")
"""
变量的名字
方法的名字 
类的名字
"""
# 算术运算符 + - * / // % ** 分别对应加 减 乘 除 取整除 取余 指数运算
print("算数运算符")
print("10+5",10+5)
print("10-5",10-5)
print("10*5",10*5)
print("10/5",10/5)
print("10//5",10//5)
print("10%5",10%5)
print("10**5",10**5)
# 赋值运算符 = += -= *= /= //= %= **=
# c+=a等效于 c=c+a
print("赋值运算符")
a = 10; b = 5
a+=b
print(a)
a=1
a//=2
print(a)