#字符串拼接可以用+号
# name = "lsx"
# age = 18  #因为age是int，但是字符串连接只能是str，所以下面要强制转换
# pro = "大数据技术"
# hobby = ("python、java")
# print("大家好，我是" + name + ',今年' + str(age) + "岁,学习的专业是" + pro + ",爱好" + hobby)

# 字符串格式化  %s 占位符
name = "lsx"
age = 18
pro = "大数据技术"
hobby = ("python、java")
print("大家好，我是%s ,今年%s岁,学习的专业是%s,爱好%s" %(name,age,pro,hobby))
#f“。。。{变量名|表达式}。。。”
print(f"我今年{age}岁，喜欢{hobby}")