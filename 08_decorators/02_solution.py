def debug(func):
    def wrapper(*args, **kwargs):
        for i in args:
            print(i) 
            
        for k, v in kwargs.items():
            print(f"{k} : {v}")
        return func(*args, **kwargs)
    return wrapper

@debug
def greet(name, greeting="Hello"):
    print(greeting, name)
    
greet("Harshit", greeting="meow" )