class anuja:
    def show(self):
        print("hello student")
class gire(anuja):
    def show(self):
        super().show()
        print("hello friends")
g=gire()
g.show()