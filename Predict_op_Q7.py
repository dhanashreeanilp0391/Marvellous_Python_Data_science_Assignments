x ="Python"
print(id(x))
x = x + "Ten"
print(id(x))

x = {1:"One",1:"ONE",2:"Two"}
print(x)

r = range(5)
print(r)
print(list(r))

b = bytes([65,66,67])
print(b)

ba= bytearray([65,66,67])
ba[0]= 97
print(ba)

x = None
print(type(x))
print(x==False)