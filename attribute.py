class Emp:
    '''this class will display
    employee name and salary'''
    def __init__(self):
        self.name="anuja"
        self.sal=90000
    def display(self):
        print("name=", self.name)
        print("sal=",self.sal)
print("emp.__Doc__",Emp.__doc__)
print("emp.__name",Emp.__name__)
print("emp.__module",Emp.__module__)
x=Emp()
print("Emp__dict__",x.__dict__)
