py_set_num={77,88}

try:
    print (py_set_num[0])
except Exception as ex:
    print("error in py_set_num[0]:",ex)
print("the value of py_set_num",py_set_num)


py_set_num.add(99)
print("the value of py_set_num",py_set_num)

py_set_num.update([44,55,66])
print("the value of py_set_num",py_set_num)

py_set_num.update([4.4,5.5,6.6],{2.2,4.4,6.6})
print("the value of py_set_num",py_set_num)
