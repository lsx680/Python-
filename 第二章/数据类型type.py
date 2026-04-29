#常见数据类型--->type()获取指定的字面量或变量的类型
num = 10
print(type(num))

print(type("hello"))

nums: float = 11.1
print(nums)


print(type(10))
print(type(33.3))
print(type(True))
print(type(None))


#常见数据类型--->isinstance(数据，类型)--->bool值；如果是，True；否则为False
print(isinstance(num,int))
print(isinstance(num,float))