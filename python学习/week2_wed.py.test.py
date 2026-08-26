# 练习题1
score = int(input("请输出你的分数: "))
if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("不及格")

#练习题2 判断一个年份是否是闰年
year = int(input("请输入一个年份："))
if (year % 4 == 0 and year % 100 != 0 )or year % 400 == 0:
    print(f"{year}是闰年")
else:
    print(f"{year}不是闰年")
