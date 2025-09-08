class student:
    def getdata(self):
        self.rno=101
        self.name="anuja"
        self.per=98.99
    def display(self):
        print("rno=",self.rno)
        print("name=",self.name)
        print("per=",self.per)
s=student()
s.getdata()
s.display()


class stu:
    def getdata(self):
        self.rno=int(input("enter the rno"))
        self.name=input("enter the name")
        self.per=float(input("enter the per"))
    def show(self):
        print("rno=",self.rno)
        print("name=",self.name)
        print("per=",self.per)
s=stu()
s.getdata()
s.show()

class stude:
    def getdata(self,r,n,p):
        self.rno=r
        self.name=n
        self.per=p
    def display(Self):
        print("rno=",self.rno)
        print("name=",self.name)
        print("per=",self.per)
s=stude()
s.getdata(101,"Anujagire",99.99)
s.display()