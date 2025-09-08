class a:
    def getab(self):
        self.a=int (input("entr the a"))
        self.b=int (input("enter the b"))
class b(a):
    def calculate (self):
        self.c=self.a+self.b
        print("sum=",self.c)
b1=b()
b1.getab()
b1.calculate()