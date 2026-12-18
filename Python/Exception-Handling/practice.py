'''
In [412]: print(__name__)
__main__

In [413]: def calculate():
     ...:     result = 10 / 0
     ...: 
     ...: calculate()
---------------------------------------------------------------------------
ZeroDivisionError                         Traceback (most recent call last)
Cell In[413], line 4
      1 def calculate():
      2     result = 10 / 0
----> 4 calculate()

Cell In[413], line 2, in calculate()
      1 def calculate():
----> 2     result = 10 / 0

ZeroDivisionError: division by zero

In [414]: try:
     ...:     num=int(input("Enter a number"))
     ...:     print(num)
     ...: except:
     ...:     print("enter valid interger")
     ...: 
Enter a numbera
enter valid interger

In [415]: try:
     ...:     num=int(input("Enter a number"))
     ...:     print(num)
     ...: except:
     ...:     print("enter valid interger")
     ...: 
Enter a number1
1

In [416]: try:
     ...:     print("Step 1")
     ...:     x = int("hello")
     ...:     print("Step 2")
     ...: 
     ...: except ValueError:
     ...:     print("Exception handled")
     ...: 
     ...: print("Step 3")
Step 1
Exception handled
Step 3

In [417]: try:
     ...:     a = int(input("Enter first number: "))
     ...:     b = int(input("Enter second number: "))
     ...: 
     ...:     result = a / b
     ...:     print(result)
     ...: 
     ...: except ValueError:
     ...:     print("Invalid input")
     ...: 
     ...: except ZeroDivisionError:
     ...:     print("Cannot divide by zero")
     ...: 
     ...: except TypeError:
     ...:     print("Invalid data types")
     ...: 
Enter first number: z
Invalid input

In [418]: try:
     ...:     a = int(input("Enter first number: "))
     ...:     b = int(input("Enter second number: "))
     ...: 
     ...:     result = a / b
     ...:     print(result)
     ...: 
     ...: except ValueError:
     ...:     print("Invalid input")
     ...: 
     ...: except ZeroDivisionError:
     ...:     print("Cannot divide by zero")
     ...: 
     ...: except TypeError:
     ...:     print("Invalid data types")
     ...: 
Enter first number: 10
Enter second number: 0
Cannot divide by zero

In [419]: for cls in [B, C, D]:
     ...:     try:
     ...:         raise cls()
     ...: 
     ...:     except D:
     ...:         print("D")
     ...: 
     ...:     except C:
     ...:         print("C")
     ...: 
     ...:     except B:
     ...:         print("B")
     ...: 
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[419], line 3
      2 try:
----> 3     raise cls()
      5 except D:

TypeError: exceptions must derive from BaseException

During handling of the above exception, another exception occurred:

TypeError                                 Traceback (most recent call last)
Cell In[419], line 5
      2 try:
      3     raise cls()
----> 5 except D:
      6     print("D")
      8 except C:

TypeError: catching classes that do not inherit from BaseException is not allowed

In [420]: class B(Exception):
     ...:     pass
     ...: 
     ...: class C(B):
     ...:     pass
     ...: 
     ...: class D(C):
     ...:     pass
     ...: 

In [421]: for cls in [B, C, D]:
     ...:     try:
     ...:         raise cls()
     ...: 
     ...:     except D:
     ...:         print("D")
     ...: 
     ...:     except C:
     ...:         print("C")
     ...: 
     ...:     except B:
     ...:         print("B")
     ...: 
B
C
D

In [422]: try:
     ...:     raise D()
     ...: 
     ...: except B:
     ...:     print("B")
     ...: 
     ...: except C:
     ...:     print("C")
     ...: 
     ...: except D:
     ...:     print("D")
     ...: 
B

In [423]: try:
     ...:     x = int("hello")
     ...: 
     ...: except (ValueError, TypeError):
     ...:     print("Invalid operation")
     ...: 
Invalid operation

In [424]: try:
     ...:     raise Exception("spam", "eggs")
     ...: 
     ...: except Exception as inst:
     ...:     print(type(inst))
     ...:     print(inst.args)
     ...:     print(inst)
     ...: 
<class 'Exception'>
('spam', 'eggs')
('spam', 'eggs')

In [425]: try:
     ...:     raise Exception("spam", "eggs")
     ...: 
     ...: except Exception as inst:
     ...:     x, y = inst.args
     ...: 
     ...:     print(x)
     ...:     print(y)
     ...: 
spam
eggs

In [426]: try:
     ...:     number = int("100")
     ...: 
     ...: except ValueError:
     ...:     print("Conversion failed")
     ...: 
     ...: else:
     ...:     print("Conversion successful")
     ...:     print(number)
     ...: 
Conversion successful
100

In [427]: try:
     ...:     number = int("hello")
     ...: 
     ...: except ValueError:
     ...:     print("Conversion failed")
     ...: 
     ...: else:
     ...:     print("Conversion successful")
     ...: 
Conversion failed

In [428]: try:
     ...:     number = int("100")
     ...: 
     ...: except ValueError:
     ...:     print("Invalid number")
     ...: 
     ...: else:
     ...:     print("Converted:", number)
     ...:     print(10 / 0)
     ...: 
Converted: 100
---------------------------------------------------------------------------
ZeroDivisionError                         Traceback (most recent call last)
Cell In[428], line 9
      7 else:
      8     print("Converted:", number)
----> 9     print(10 / 0)

ZeroDivisionError: division by zero

In [429]: def this_fails():
     ...:     x = 1 / 0
     ...: 
     ...: try:
     ...:     this_fails()
     ...: 
     ...: except ZeroDivisionError as err:
     ...:     print("Handling:", err)
     ...: 
Handling: division by zero

In [430]: try:
     ...:     raise NameError("HiThere")
     ...: 
     ...: except NameError:
     ...:     print("Exception caught")
     ...:     raise
     ...: 
Exception caught
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
Cell In[430], line 2
      1 try:
----> 2     raise NameError("HiThere")
      4 except NameError:
      5     print("Exception caught")

NameError: HiThere

In [431]: try:
     ...:     open("database.sqlite")
     ...: 
     ...: except OSError:
     ...:     raise RuntimeError("Unable to handle error")
     ...: 
---------------------------------------------------------------------------
FileNotFoundError                         Traceback (most recent call last)
Cell In[431], line 2
      1 try:
----> 2     open("database.sqlite")
      4 except OSError:

File /opt/miniconda3/lib/python3.13/site-packages/IPython/core/interactiveshell.py:326, in _modified_open(file, *args, **kwargs)
    320     raise ValueError(
    321         f"IPython won't let you open fd={file} by default "
    322         "as it is likely to crash IPython. If you know what you are doing, "
    323         "you can use builtins' open."
    324     )
--> 326 return io_open(file, *args, **kwargs)

FileNotFoundError: [Errno 2] No such file or directory: 'database.sqlite'

During handling of the above exception, another exception occurred:

RuntimeError                              Traceback (most recent call last)
Cell In[431], line 5
      2     open("database.sqlite")
      4 except OSError:
----> 5     raise RuntimeError("Unable to handle error")

RuntimeError: Unable to handle error

In [432]: def connect():
     ...:     raise ConnectionError("Connection failed")
     ...: 
     ...: try:
     ...:     connect()
     ...: 
     ...: except ConnectionError as exc:
     ...:     raise RuntimeError("Failed to open database") from exc
     ...: 
---------------------------------------------------------------------------
ConnectionError                           Traceback (most recent call last)
Cell In[432], line 5
      4 try:
----> 5     connect()
      7 except ConnectionError as exc:

Cell In[432], line 2, in connect()
      1 def connect():
----> 2     raise ConnectionError("Connection failed")

ConnectionError: Connection failed

The above exception was the direct cause of the following exception:

RuntimeError                              Traceback (most recent call last)
Cell In[432], line 8
      5     connect()
      7 except ConnectionError as exc:
----> 8     raise RuntimeError("Failed to open database") from exc

RuntimeError: Failed to open database

In [433]: class InvalidAgeError(Exception):
     ...:     pass
     ...: 

In [434]: age = -10
     ...: 
     ...: if age < 0:
     ...:     raise InvalidAgeError("Age cannot be negative")
     ...: 
---------------------------------------------------------------------------
InvalidAgeError                           Traceback (most recent call last)
Cell In[434], line 4
      1 age = -10
      3 if age < 0:
----> 4     raise InvalidAgeError("Age cannot be negative")

InvalidAgeError: Age cannot be negative

In [435]: class InvalidAgeError(Exception):
     ...:     pass
     ...: 
     ...: try:
     ...:     age = -10
     ...: 
     ...:     if age < 0:
     ...:         raise InvalidAgeError("Age cannot be negative")
     ...: 
     ...: except InvalidAgeError as err:
     ...:     print(err)
     ...: 
Age cannot be negative

In [436]: class InsufficientBalanceError(Exception):
     ...:     pass
     ...: 
     ...: 
     ...: def withdraw(balance, amount):
     ...: 
     ...:     if amount > balance:
     ...:         raise InsufficientBalanceError(
     ...:             "Insufficient account balance"
     ...:         )
     ...: 
     ...:     return balance - amount
     ...: 
     ...: 
     ...: try:
     ...:     print(withdraw(1000, 1500))
     ...: 
     ...: except InsufficientBalanceError as err:
     ...:     print("Transaction failed:", err)
     ...: 
Transaction failed: Insufficient account balance

In [437]: try:
     ...:     print("Inside try")
     ...:     raise ValueError("Error occurred")
     ...: 
     ...: except ValueError:
     ...:     print("Exception handled")
     ...: 
     ...: finally:
     ...:     print("Finally executed")
     ...: 
Inside try
Exception handled
Finally executed

In [438]: try:
     ...:     print("Inside try")
     ...: 
     ...: finally:
     ...:     print("Finally executed")
     ...: 
Inside try
Finally executed

In [439]: try:
     ...:     raise ValueError("Something failed")
     ...: 
     ...: finally:
     ...:     print("Cleanup executed")
     ...: 
Cleanup executed
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[439], line 2
      1 try:
----> 2     raise ValueError("Something failed")
      4 finally:
      5     print("Cleanup executed")

ValueError: Something failed

In [440]: def test():
     ...: 
     ...:     errors = [
     ...:         OSError("Error 1"),
     ...:         SystemError("Error 2")
     ...:     ]
     ...: 
     ...:     raise ExceptionGroup("Multiple failures", errors)
     ...: 
     ...: 
     ...: test()
  + Exception Group Traceback (most recent call last):
  |   File "/opt/miniconda3/lib/python3.13/site-packages/IPython/core/interactiveshell.py", line 3667, in run_code
  |     exec(code_obj, self.user_global_ns, self.user_ns)
  |     ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |   File "<ipython-input-440-ea3a0c488c6e>", line 11, in <module>
  |     test()
  |     ~~~~^^
  |   File "<ipython-input-440-ea3a0c488c6e>", line 8, in test
  |     raise ExceptionGroup("Multiple failures", errors)
  | ExceptionGroup: Multiple failures (2 sub-exceptions)
  +-+---------------- 1 ----------------
    | OSError: Error 1
    +---------------- 2 ----------------
    | SystemError: Error 2
    +------------------------------------

In [441]: try:
     ...:     test()
     ...: 
     ...: except Exception as err:
     ...:     print(type(err))
     ...:     print(err)
     ...: 
<class 'ExceptionGroup'>
Multiple failures (2 sub-exceptions)

In [442]: def test():
     ...: 
     ...:     raise ExceptionGroup(
     ...:         "Multiple errors",
     ...:         [
     ...:             OSError("File error"),
     ...:             SystemError("System error")
     ...:         ]
     ...:     )
     ...: 
     ...: 
     ...: try:
     ...:     test()
     ...: 
     ...: except* OSError:
     ...:     print("Handling OS errors")
     ...: 
     ...: except* SystemError:
     ...:     print("Handling system errors")
     ...: 
Handling OS errors
Handling system errors

In [443]: try:
     ...:     raise ExceptionGroup(
     ...:         "Errors",
     ...:         [
     ...:             OSError("File"),
     ...:             SystemError("System"),
     ...:             RecursionError("Recursion")
     ...:         ]
     ...:     )
     ...: 
     ...: except* OSError:
     ...:     print("OS handled")
     ...: 
     ...: except* SystemError:
     ...:     print("System handled")
     ...: 
OS handled
System handled
  + Exception Group Traceback (most recent call last):
  |   File "/opt/miniconda3/lib/python3.13/site-packages/IPython/core/interactiveshell.py", line 3667, in run_code
  |     exec(code_obj, self.user_global_ns, self.user_ns)
  |     ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |   File "<ipython-input-443-7c22787bb41d>", line 2, in <module>
  |     raise ExceptionGroup(
  |     ...<6 lines>...
  |     )
  | ExceptionGroup: Errors (1 sub-exception)
  +-+---------------- 1 ----------------
    | RecursionError: Recursion
    +------------------------------------

In [444]: try:
     ...:     raise TypeError("Invalid type")
     ...: 
     ...: except Exception as err:
     ...: 
     ...:     err.add_note("Error occurred during data processing")
     ...:     err.add_note("Input received from external source")
     ...: 
     ...:     raise
     ...: 
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[444], line 2
      1 try:
----> 2     raise TypeError("Invalid type")
      4 except Exception as err:
      6     err.add_note("Error occurred during data processing")

TypeError: Invalid type
Error occurred during data processing
Input received from external source

In [445]: errors = []
     ...: 
     ...: for i in range(3):
     ...: 
     ...:     try:
     ...:         raise ValueError("Invalid data")
     ...: 
     ...:     except Exception as err:
     ...:         err.add_note(f"Iteration: {i + 1}")
     ...:         errors.append(err)
     ...: 

In [446]: raise ExceptionGroup()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[446], line 1
----> 1 raise ExceptionGroup()

TypeError: BaseExceptionGroup.__new__() takes exactly 2 arguments (0 given)

In [447]: raise ExceptionGroup()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[447], line 1
----> 1 raise ExceptionGroup()

TypeError: BaseExceptionGroup.__new__() takes exactly 2 arguments (0 given)

In [448]: raise ExceptionGroup("Error",errors)
  + Exception Group Traceback (most recent call last):
  |   File "/opt/miniconda3/lib/python3.13/site-packages/IPython/core/interactiveshell.py", line 3667, in run_code
  |     exec(code_obj, self.user_global_ns, self.user_ns)
  |     ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |   File "<ipython-input-448-f96d31f2414f>", line 1, in <module>
  |     raise ExceptionGroup("Error",errors)
  | ExceptionGroup: Error (3 sub-exceptions)
  +-+---------------- 1 ----------------
    | Traceback (most recent call last):
    |   File "<ipython-input-445-f10ef824033e>", line 6, in <module>
    |     raise ValueError("Invalid data")
    | ValueError: Invalid data
    | Iteration: 1
    +---------------- 2 ----------------
    | Traceback (most recent call last):
    |   File "<ipython-input-445-f10ef824033e>", line 6, in <module>
    |     raise ValueError("Invalid data")
    | ValueError: Invalid data
    | Iteration: 2
    +---------------- 3 ----------------
    | Traceback (most recent call last):
    |   File "<ipython-input-445-f10ef824033e>", line 6, in <module>
    |     raise ValueError("Invalid data")
    | ValueError: Invalid data
    | Iteration: 3
    +------------------------------------

In [449]: class InvalidAgeError(Exception):
     ...:     pass
     ...: 

In [450]: def process_age(value)
  Cell In[450], line 1
    def process_age(value)
                          ^
SyntaxError: expected ':'


In [451]: def process_age(value):
     ...:     try:
     ...:         age=int(value)
     ...:         if(age<0):
     ...:             raise InvalidAgeError("Age cannot be negative")
     ...:     except ValueError as err:
     ...:         print("Conversion Error :", err)
     ...:         raise
     ...:      "
  File <string>:9
    "
     ^
IndentationError: unindent does not match any outer indentation level


In [453]: def process_age(value):
     ...:     try:
     ...:         age=int(value)
     ...:         if(age<0):
     ...:             raise InvalidAgeError("Age cannot be negative")
     ...:     except ValueError as err:
     ...:         print("Conversion Error :", err)
     ...:         raise
     ...:     except InvalidAgeError as err:
     ...:         print("Age validation error :",age)
     ...:         raise
     ...:     else:
     ...:         print("Valid Age: ",age)
     ...:         return age
     ...:     finally:
     ...:         print("Age processing completed")
     ...: 

In [454]: try:
     ...:     process_age("-10")
     ...: except InvalidAgeError as err:
     ...:     print("Caller Handeled",err)
     ...: 
Age validation error : -10
Age processing completed
Caller Handeled Age cannot be negative

In [455]: 
'''