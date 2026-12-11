class JiSuanJi1:
    def __init__(self, name, color, price):
        self.name=name
        self.color=color
        self.price=price
    def running(self):
        print(f"{self.name} is running")
    def total_cost(self,discount=0.1):
        """计算折扣后的总成本
        :param discount: 折扣率
        :return: 折扣后的总成本
        """
        return self.price*(1-discount)
    
    def __str__(self)->str:
        return f"{self.name} is {self.color} and costs {self.price}"
     
    def __eq__(self, value) -> bool:
        return self.name==value.name and self.color==value.color and self.price==value.price
    
    def __lt__(self, other):
        return self.price < other.price

# 测试
abc=JiSuanJi1('abc', 'red', 1000)
print(abc.total_cost(0.5)) 
print(abc.total_cost()) 
abc.running()
abc2=JiSuanJi1('a5c', 're1d', 10550)
print(abc<abc2)
