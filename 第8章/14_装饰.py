# 前置知识一：
# 1.每次调用函数时，Python 都会为函数创建一个新的局部作用域
# 2.函数执行完毕后，这个局部作用域会被销毁，其中的局部变量会随之释放

# def outer():
#     num = 255
#     num += 255
#     return num
#
# result1 = outer()
# result2 = outer()
# print(result1 is result2)

# 前置知识二：
# 1.在python中，【内层函数】可以访问其【外层函数】作用域中的变量
# 2.访问外层函数变量无需使用 nonlocal 关键字；但修改外层变量时，需要使用 nonlocal 关键字
# def outer():
#     num = 255
#
#     def inner():
#         nonlocal num
#         num = 1
#         print(num)
#         return num
#
#     inner()
#
#     # 在inner函数中修改了 Num, 但并不会影响到外层函数的 num。
#     # 虽然它是使用了，但不代表它能修改（在没有使用 nonlocal 关键字的时候
#     # 但如果加了 nonlocal num, 就会修改，因为这个时候，内部是直接使用外部的 num 变量了。
#     print(num)
# outer()


# 什么是闭包？ —— 闭包 = 嵌套函数，并且内部函数引用了外层的变量
# 闭包产生的条件：
#   1. 要有函数嵌套
#   2. 在【内层函数】中，要访问【外层函数】的变量。
#   3. 并且外层函数要返回【内层函数】。只有返回了内层函数，闭包才能“活下来“不然闭包会”昙花一现“，它确实出现过，不过马上就被销毁了，所以”看不到“。

def outer():
    num = 254

    def inner():
        nonlocal num
        num += 1
        # print(num)
        return num

    return inner

# 这里是用另外一个变量指向outer(), 然后这个变量就代指了 inner 函数，调用这个变量，就是调用 inner 函数
# 并且这样的话，闭包才是原来的那一个。不然每次执行outer()的话，每次都是一个新的闭包，就不行了。
f = outer()
print(f())

f1 = outer()
print(f1())

print(f is f1)  # False 因为不是同个闭包
print(f() is f1())  # 返回值 < 255 时，是同一个对象，大于255时，不是同一个对象

# 结论
# 1. outer函数中， 被inner所使用到的那些变量，会被封存到闭包单元中。
# 2. 这些cell 会组成一个 __closure__ 元组，最终放在了 inner 函数身上。

print(f.__closure__)
print(f.__closure__[0].cell_contents)



