# bool类型和比较运算符
# 定义变量存储布尔类型数据
bool_1 = True
print(bool_1,type(bool_1))
# 通过比较运算符获得布尔类型数据
result = 10>5
print(f"10>5的结果是{result},数据类型是{type(result)}")
reult = "hello" == "hi"
print(f"'hello' == 'hi'的结果是{reult},数据类型是{type(reult)}")
a = 10
b = 5
print(f"10!=5的结果是{a!=b},数据类型是{type(a!=b)}")
# if语句的基本格式
# if 条件:
#       逻辑代码
age = 10
if age >= 18:
    print(f"你的年龄是{age},你已经成年了")
print("程序结束")
# 练习题
print("游乐场成人收费，儿童免费")
age = int(input("请输入你的年龄："))
if age >= 18:
    print(f"你的年龄是{age},你已成年，需补票10元")
else:
    print("你可以免费游玩")
print("祝你游玩愉快")
# 练习题
hight = float(input("请输入你的身高："))
if hight >120:
    print(f"你的身高是{hight}厘米,需购票10元")
else:
    print("你可以免费游玩")
print("祝你玩得愉快")
# if elif else 语句
# height = float(input("请输入你的身高(cm)："))
# vip_level = int(input("请输入你的会员等级(1-5)："))
# age = int(input("请输入你的年龄："))
if float(input("请输入你的身高(cm)：")) >120:
    print("你可以免费游玩")
elif int(input("请输入你的会员等级(1-5)：")) >3:
    print("你可以免费游玩！")
elif int(input("请输入你的年龄：")) >=18:
    print("你可以免费游玩！！")
else:
    print("请付费")
# 练习题
num = 99
if int(input("请输入第一次想猜的数字：")) == num:
    print("恭喜你猜对了")
elif int(input("请输入第二次想猜的数字：")) == num:
    print("第二次猜对了")
elif int(input("请输入第三次想猜的数字：")) == num:
    print("第三次猜对了")
else:
    print(f"三次猜都猜错了，数字是{num}")
# 判断语句的嵌套
if int(input("请输入你的身高(cm)：")) >120:
    print("身高超出限制不可以免费玩")
    print("但是如果会员等级超过3级可以免费玩")
    if int(input("请输入你的会员等级(1-5)：")) >3:
        print("高级会员，你可以免费游玩！")
    else:
        print("请付费")
else:
    print("小朋友，你可以免费游玩")

# 练习题
import random
num = random.randint(1,10)
num1 = int(input("请输入第一次想猜的数字："))
if num1 == num:
    print("恭喜你猜对了")
else:
    if num1 <num:
        print("你猜的数字太小了")
    else:
        print("你猜的数字太大了")
    num1 = int(input("请输入第二次想猜的数字："))
    if num1 == num:
        print("恭喜你第二次猜对了")
    else:
        if num1 <num:
            print("你猜的数字太小了")
        else:
            print("你猜的数字太大了")
        num1 = int(input("请输入第三次想猜的数字："))
        if num1 == num:
            print("恭喜你第三次猜对了")
        else:
            if num1 <num:
                print("你猜的数字太小了")
            else:
                print("你猜的数字太大了")
            print(f"三次猜都猜错了，数字是{num}")
    
    
    

