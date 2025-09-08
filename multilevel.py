class first:
    def geta(self):
        a=int(input("enter a value"))
class second(first):
    def getb(self):
        b=int(input("enter the b value"))
class addition(second,first):
    def calculate(self):
        self.c= self.a+self.b
        print("sum=",self.c)

a=addition()
a.geta()
a.getb()
a.calculate()