x = 100

# def func():
#     global x
#     x = 12 
    
# print(x) #prints 100 
# func() #After function calling
# print(x) #prints 12

def func(num):
    def local(x):
        return x ** num 
    return local 

f = func(3) #Here 3 is value of num
print(f) # <function func.<locals>.local at 0x000002234AF8C0E0> gives memory address of local function
print(f(3)) # Here 3 is value of x