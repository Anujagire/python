class c:
    def show(self):
        self.a=10
        self.__b=20
class D(c):
    def show1(self):
        print(self.a)
        print(self.b)
d=D()
d.show()
d.show1()