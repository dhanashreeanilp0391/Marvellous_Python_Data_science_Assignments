import sys

Variable1 = int(input("Enter the variable to check the details : "))
print("Datatype if variable : ",type(Variable1))
print("Memory address of variable is : ",id(Variable1))
print("Size in bytes of variable : ",sys.getsizeof(Variable1))
