username = "anaskhan"

def func ():
    username = "anas"
    print(username)

print(username)
func()



x = 99 
# def func2(y):
#     z = x + y
#     return z

# result = func2(1)
# print(result)



# def func3():
#     global x
#     x= 12
    

# func3()
# print(x)


def f1():
    x = 88
    def f2():
        print(x)
    return f2
myresult = f1()
myresult()





def chai(num):
    def act(x):
        return x ** num
    return act

def chai():
    def act(x):
        return x ** 2
    return act

f = chai(2)
g = chai(3)

print(f)
print(g)







