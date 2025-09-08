class Triangle:
    def getdata(self):
        self.b=int(input("enter b"))
        self.h=int(input("enter h"))
    def calculate(self):
            self.area=self.b*self.h
    def show(self):
            print("area=",self.area)
T=Triangle()
T.getdata()
T.calculate()
T.show()