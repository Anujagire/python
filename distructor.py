class example:
    def __init__(self):
        print("object created")
    def __del__(self):
        print("object distroy")
e=example()
del e