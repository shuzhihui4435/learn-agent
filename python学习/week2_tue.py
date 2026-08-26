# 字符串
print("字符串")
# 字符串的创建 三种定义形式
# 单引号定义法
name = '张三'
print(name)
# 双引号定义法
name = "张三1"
print(name)
# 三引号定义法
name = """张三2"""
print(name)
# 三引号定义法和多行注释的写法一样 同样支持换行操作
# 如果创建的字符串中有单引号 那么必须使用双引号定义
# 如果创建的 字符串中有双引号 那么必须使用单引号定义
# 可以使用转义字符（\）来将引号解除效用 变成普通字符串
name = '张三\'张三'
print(name)
# 字符串的拼接
name = '张三'
age = 25
print(name,"今年",age,"岁")
print(name + "今年" + str(age) + "岁")
# 占位符拼接
# python支持非常多的数据类型占位
# %s将内容转成字符串放入占位位置 %d 将内容转成整数放入占位位置 %f 将内容转成浮点数放入占位位置
name = '张三'
tel = 12345.678901
print("%s的电话是%d"%(name,tel))
# 格式化字符串 数字精度控制
# m，控制宽度 设置的宽度小于数字自身时不生效
# .n控制精度 
money = 123456.789555
print("宽度15保留小数点后两位%15.2f"%money)
# 格式化字符串 
# 语法 f"内容{变量}内容{变量}"
print(f"{name}今年{age}岁财富值为{money:15.2f}")
print(f"{name}的类型是{type(name)}")
print(f"1*1的结果是{1*1}")
# 练习题
name = '字节跳动'
stock_price = 100
stock_code = 'BTD'
price_change = 1.2
growth_days = 50
print(f"公司：{name},股票代码：{stock_code},股票价格：{stock_price},价格涨幅：{price_change},增长天数：{growth_days}经过{growth_days}天涨幅为{stock_price*(price_change**growth_days):.2f}")
# input语句 获取用户输入
# input（）
print("input语句")
print(input("请输入内容："))
print("请输入你的名字：")
name = input()
print(f"你的名字时：{name}")
# 优化
print(input("请告诉我你是谁？"))
print(f"你的名字时：{name}")
num=input("请输入数字：")
print(f"你输入的数字类型是：{type(int(num))}")
# 练习题
user_name = input("请输入用户名：")
user_type = type(user_name)
print(f"您好：{user_name},您是尊贵的{user_type}用户")