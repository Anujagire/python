class Cir:
    def getdata(self):
        self.r=int(input("enter the r"))
    def calculate(self):
        self.area=2*3.14*self.r
    def show(self):
        print("area of circumference=",self.area)
C=Cir()
C.getdata()
C.calculate()
C.show()