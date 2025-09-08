class Addition:
   def getdata(self):
    self.a=int(input("enter the a"))
    self.b=int(input("enter the b"))
    self.c=self.a+self.b
   def show(self):
    print("c=",self.c)
A=Addition()
A.getdata()
A.show()
