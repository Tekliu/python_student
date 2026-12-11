class Car:
    def __init__(self, brand,color, model,owner):
        self.brand = brand
        self.color = color
        self.model = model
        self.__owner = owner#私有属性
    def start(self):
        print(f"{self.brand} {self.model} start")
    def stop(self):
        print(f"{self.brand} {self.model} stop")
    def __control(self):
        print(f"{self.brand} {self.model} control")
    def get_owner(self):
        return self.__owner[0:1]+"**"
class Bus(Car):
    def start(self):
        super().start()
        print(f"{self.brand} {self.model} bus start go og og")
    pass
if __name__ == "__main__":
        
    car1=Bus("Audi","red","A4","张三")
        
    car1.start()

    car1.stop()
    print(car1.get_owner())
    #car1._Bus__control()# type: ignore
