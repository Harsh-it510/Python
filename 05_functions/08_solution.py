def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")
        
print_kwargs(name = "Harshit", age = 20, gender = "Male")