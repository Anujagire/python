class first:
    def getb(self):
        b=int(input("enter the b"))
class second:
    def geth(self):
        c=int(input("enter the h"))
class final(first,second):
    def calculate(self):
        self.area =1/2.0*self.b*self.h
        print("area of tri=",self.area)
f=final()
f.getb()
f.geth()
f.calculate()
    