# def putput():
#     print("hello world")
#     print("==============")
# # putput()    
def sCirculate(a:int,b:int=0 ) -> int:
    """ 
    a底b高
    s是面积
    """
    s=a*b
    return s 
# print(sCirculate(2,3))
# def aCirculate(*args):
#     """ 
#     *args是可变参数
#     a底b高
#     s是面积
#     """
#     s=args[0]*args[1]
#     return s 
# # print(aCirculate(2,3))
# # help(aCirculate)
# def f1(*args,**kwargs):
#     sum=0
#     if kwargs.get("pan") is not None or args.get("pan") is not None:        
#         for key,value in kwargs.items():
#             sum+=kwargs.get(key)
#     return sum
# print(f1(1,2,3,pan=5))
# hello=lambda : print("hello world")
# add=lambda a,b:a+b
# hello()
# print(add(1,2))

# yu_list=["adam","bob","charlie","david","edith","frankq"]
# yu_list.sort(key=lambda item:len(item))
# print(yu_list)
# def jiecheng(b,c):
#     """计算b的阶乘和"""
#     c*=b
#     if b==1:
#         return c
#     return jiecheng(b-1,c)
# print(jiecheng(int(input("请输入数字1：")),1))

# a: int = 1
# name :list = ["adam","bob","charlie","david","edith","frankq"]
# name.append(222)
# print(name)

