
def decorator(func):
    def wrapper():
        print("სანამ ფუნქცია შესრულდება...")
        func()
        print("ფუნქციის შესრულების შემდეგ...")
    return wrapper

@decorator
def greet():
    print("hello world")


greet()

