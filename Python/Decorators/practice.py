'''
In [3]: def decorator(func):
   ...:     def wrapper():
   ...:         print("Before calling the function.")
   ...:         func()
   ...:         print("After calling the function.")
   ...:     return wrapper
   ...: 
   ...: @decorator
   ...: def greet():
   ...:     print("Hello, World!")
   ...: greet()
Before calling the function.
Hello, World!
After calling the function.

In [4]: def greet():
   ...:     print("Hello!")
   ...: 
   ...: def execute(func):
   ...:     print("Executing function")
   ...:     func()
   ...: 
   ...: execute(greet)
Executing function
Hello!

In [5]: def outer():
   ...: 
   ...:     def inner():
   ...:         print("Inside inner function")
   ...: 
   ...:     return inner
   ...: 
   ...: 
   ...: result = outer()
   ...: 
   ...: result()
Inside inner function

In [6]: def greet():
   ...:     print("Hello")
   ...: 

In [7]: def decorator(func):
   ...:     def wrapper():
   ...:         print("Start")
   ...:         func()
   ...:         print("Finished")
   ...:     return wrapper
   ...: 

In [8]: greet=decorator(greet)

In [9]: greet()
Start
Hello
Finished

In [10]: @decorator
    ...: def my_greet():
    ...:     print("Hello shivendra")
    ...: 

In [11]: my_greet()
Start
Hello shivendra
Finished

In [12]: def decorator(func):
    ...:     def wrapper(*args,**kwargs):
    ...:         print("Start")
    ...:         func(*args,**kwargs)
    ...:         print("End")
    ...:     return wrapper
    ...: 

In [13]: @decorator
    ...: def greet(name):
    ...:     print(f"Hello {name}")
    ...: 

In [14]: greet("Shivendra")
Start
Hello Shivendra
End

In [15]: def outer():
    ...: 
    ...:     message = "Hello Python"
    ...: 
    ...:     def inner():
    ...:         print(message)
    ...: 
    ...:     return inner
    ...: 
    ...: 
    ...: result = outer()
    ...: 
    ...: print(result.__closure__)
(<cell at 0x105e057b0: str object at 0x105e3d1b0>,)

In [16]: print(result.__closure__[0].cell_contents)
Hello Python

In [17]: def repeat(times):
    ...:     def decorator(func):
    ...:         def wrapper(*args, **kwargs):
    ...:             for i in range(times):
    ...:                 func(*args,**kwargs)
    ...:         return wrapper
    ...:     return decorator
    ...: 

In [18]: @repeat(3)
    ...: def greet(name):
    ...:     return f"Hello {name}"
    ...: 

In [19]: greet()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[19], line 1
----> 1 greet()

Cell In[17], line 5, in repeat.<locals>.decorator.<locals>.wrapper(*args, **kwargs)
      3 def wrapper(*args, **kwargs):
      4     for i in range(times):
----> 5         func(*args,**kwargs)

TypeError: greet() missing 1 required positional argument: 'name'

In [20]: @repeat(3)
    ...: def greet(name):
    ...:     print( f"Hello {name}")
    ...: 

In [21]: greet()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[21], line 1
----> 1 greet()

Cell In[17], line 5, in repeat.<locals>.decorator.<locals>.wrapper(*args, **kwargs)
      3 def wrapper(*args, **kwargs):
      4     for i in range(times):
----> 5         func(*args,**kwargs)

TypeError: greet() missing 1 required positional argument: 'name'

In [22]: def repeat(times):
    ...: 
    ...:     def decorator(func):
    ...: 
    ...:         def wrapper(*args, **kwargs):
    ...: 
    ...:             for i in range(times):
    ...:                 func(*args, **kwargs)
    ...: 
    ...:         return wrapper
    ...: 
    ...:     return decorator
    ...: 
    ...: 
    ...: @repeat(3)
    ...: def greet():
    ...:     print("Hello!")
    ...: 
    ...: 
    ...: greet()
Hello!
Hello!
Hello!

In [23]: from functools import wraps

In [24]: def decorator(func):
    ...: 
    ...:     @wraps(func)
    ...:     def wrapper(*args,**kwargs):
    ...:         return func(*args,**kwargs)
    ...:     return wrapper
    ...: 

In [25]: @decorator
    ...: def greet():
    ...:     pass
    ...: 

In [26]: @decorator
    ...: def greet():
    ...:     """This function is greet"""
    ...:     pass
    ...: 

In [27]: greet.__name__
Out[27]: 'greet'

In [28]: greet.__doc__
Out[28]: 'This function is greet'

In [29]: greet.__wrapped__
Out[29]: <function __main__.greet()>

In [30]: def decor1(func):
    ...: 
    ...:     def wrapper():
    ...:         print("Decor1 start")
    ...:         func()
    ...:         print("Decor1 end")
    ...: 
    ...:     return wrapper
    ...: 
    ...: 
    ...: def decor2(func):
    ...: 
    ...:     def wrapper():
    ...:         print("Decor2 start")
    ...:         func()
    ...:         print("Decor2 end")
    ...: 
    ...:     return wrapper
    ...: 
    ...: 
    ...: @decor1
    ...: @decor2()
    ...: def greet():
    ...:     print("Hello!")
    ...: 

In [31]: greet()
Decor1 start
Decor2 start
Hello!
Decor2 end
Decor1 end

In [32]: from functools import wraps
    ...: 
    ...: 
    ...: def logger(func):
    ...: 
    ...:     @wraps(func)
    ...:     def wrapper(*args, **kwargs):
    ...: 
    ...:         print(f"Calling {func.__name__}")
    ...: 
    ...:         result = func(*args, **kwargs)
    ...: 
    ...:         print(f"Finished {func.__name__}")
    ...: 
    ...:         return result
    ...: 
    ...:     return wrapper
    ...: 
    ...: 
    ...: @logger
    ...: def calculate(a, b):
    ...:     return a + b
    ...: 
    ...: 
    ...: print(calculate(10, 20))
Calling calculate
Finished calculate
30

In [33]: import time
    ...: from functools import wraps
    ...: 
    ...: 
    ...: def calculate_time(func):
    ...: 
    ...:     @wraps(func)
    ...:     def wrapper(*args, **kwargs):
    ...: 
    ...:         start = time.perf_counter()
    ...: 
    ...:         result = func(*args, **kwargs)
    ...: 
    ...:         end = time.perf_counter()
    ...: 
    ...:         print(f"Execution time: {end - start:.6f} seconds")
    ...: 
    ...:         return result
    ...: 
    ...:     return wrapper
    ...: 
    ...: 
    ...: @calculate_time
    ...: def task():
    ...:     time.sleep(1)
    ...:     print("Task completed")
    ...: 
    ...: 
    ...: task()
Task completed
Execution time: 1.005451 seconds

In [34]: from functools import wraps
    ...: 
    ...: 
    ...: def authenticate(func):
    ...: 
    ...:     @wraps(func)
    ...:     def wrapper(user):
    ...: 
    ...:         if not user["logged_in"]:
    ...:             print("Access denied")
    ...:             return
    ...: 
    ...:         return func(user)
    ...: 
    ...:     return wrapper
    ...: 
    ...: 
    ...: @authenticate
    ...: def dashboard(user):
    ...:     print(f"Welcome {user['name']}")
    ...: 
    ...: 
    ...: user1 = {
    ...:     "name": "Alex",
    ...:     "logged_in": True
    ...: }
    ...: 
    ...: user2 = {
    ...:     "name": "John",
    ...:     "logged_in": False
    ...: }
    ...: 
    ...: 
    ...: dashboard(user1)
    ...: dashboard(user2)
Welcome Alex
Access denied

In [35]: 
'''