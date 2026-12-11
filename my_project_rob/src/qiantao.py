def f1():
    print("f1 is runing")
    f2()
    print("f1 is ending")
def f2():
    print("f2 is runing")
    f3()
    print("f2 is ending")
def f3():
    print("f3 is runing")

    print("f3 is ending") 

f1()
