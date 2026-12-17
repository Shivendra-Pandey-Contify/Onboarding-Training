'''

In [264]: class Employee:
     ...: 
     ...:     def __init__(self, name, age, position, joining_year):
     ...:         self.name = name
     ...:         self.age = age
     ...:         self.position = position
     ...:         self.joining_year = joining_year
     ...: 
     ...:     def display(self):
     ...:         return f"{self.name} works as {self.position}"
     ...: 
     ...: 
     ...: emp1 = Employee("James Kirk", 34, "Captain", 2265)
     ...: emp2 = Employee("Spock", 35, "Science Officer", 2254)
     ...: 
     ...: print(emp1.display())
     ...: print(emp2.display())
James Kirk works as Captain
Spock works as Science Officer

In [265]: class Dog:
     ...:     pass
     ...: 

In [266]: type(Dog)
Out[266]: type

In [267]: type(int)
Out[267]: type

In [268]: type(str)
Out[268]: type

In [269]: class Dog:
     ...:     def __init__(self, name, age):
     ...:         self.name=name
     ...:         self.age=age
     ...: 

In [270]: class Dog:
     ...:     def __init__(self, name, age):
     ...:         self.name=name
     ...:         self.age=age
     ...: 

In [271]: dog1=Dog("sheero",2)

In [272]: type(Dog)
Out[272]: type

In [273]: type(dog1)
Out[273]: __main__.Dog

In [274]: class Test:
     ...:     def __new__(cls):
     ...:         print("Creating object")
     ...:         return super().__new__(cls)
     ...: 

In [275]: class Test:
     ...:     def __new__(cls):
     ...:         print("Creating object")
     ...:         return super().__new__(cls)
     ...:     def
  Cell In[275], line 5
    def
       ^
SyntaxError: invalid syntax


In [276]: class Test:
     ...:     def __new__(cls):
     ...:         print("Creating object")
     ...:         return super().__new__(cls)
     ...:     def __init__(self):
     ...:         print("Initializing object")
     ...: 

In [277]: obj= Test()
Creating object
Initializing object

In [278]: class Dog:
     ...: 
     ...:     def __init__(self, name):
     ...:         self.name = name
     ...: 
     ...:     def speak(self):
     ...:         return f"{self.name} says Woof"
     ...: 
     ...: 
     ...: dog1 = Dog("Buddy")
     ...: 
     ...: print(dog1.speak())
Buddy says Woof

In [279]: Dog.speak(dog1)
Out[279]: 'Buddy says Woof'

In [280]: print(dog1.speek)
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
Cell In[280], line 1
----> 1 print(dog1.speek)

AttributeError: 'Dog' object has no attribute 'speek'

In [281]: Dog.speek
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
Cell In[281], line 1
----> 1 Dog.speek

AttributeError: type object 'Dog' has no attribute 'speek'

In [282]: Dog.speak
Out[282]: <function __main__.Dog.speak(self)>

In [283]: dog1.speak
Out[283]: <bound method Dog.speak of <__main__.Dog object at 0x102fa3cb0>>

In [284]: print(dog1.speak.__self__)
<__main__.Dog object at 0x102fa3cb0>

In [285]: print(dog1.speak.__func__)
<function Dog.speak at 0x106c4c720>

In [286]: class Dog:
     ...: 
     ...:     species = "Canis familiaris"
     ...: 
     ...:     def __init__(self, name, age):
     ...:         self.name = name
     ...:         self.age = age
     ...: 
     ...: 
     ...: d1 = Dog("Buddy", 9)
     ...: d2 = Dog("Miles", 4)

In [287]: print(d1.__dict__)
     ...: print(d2.__dict__)
     ...: print(Dog.__dict__["species"])
{'name': 'Buddy', 'age': 9}
{'name': 'Miles', 'age': 4}
Canis familiaris

In [288]: print(d1.species)
     ...: print(d2.species)
Canis familiaris
Canis familiaris

In [289]: class Dog:
     ...:     tricks=[]
     ...: 

In [290]: class Dog:
     ...:     tricks=[]
     ...:     def __init__(self, name):
     ...:         self.name=name
     ...:     def add_trick(self,trick):
     ...:         tricks.append(trick)
     ...: 

In [291]: d1=Dog("Buddy")

In [292]: d2=Dog("Max")

In [293]: d1.add_trick("rolling")
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
Cell In[293], line 1
----> 1 d1.add_trick("rolling")

Cell In[290], line 6, in Dog.add_trick(self, trick)
      5 def add_trick(self,trick):
----> 6     tricks.append(trick)

NameError: name 'tricks' is not defined

In [294]: class Dog:
     ...:     tricks = []
     ...: 
     ...:     def __init__(self, name):
     ...:         self.name = name
     ...: 
     ...:     def add_trick(self, trick):
     ...:         self.tricks.append(trick)
     ...: 
     ...: 
     ...: d1 = Dog("Buddy")
     ...: d2 = Dog("Miles")
     ...: 
     ...: d1.add_trick("Roll over")
     ...: d2.add_trick("Play dead")
     ...: 
     ...: print(d1.tricks)
     ...: print(d2.tricks)
['Roll over', 'Play dead']
['Roll over', 'Play dead']

In [295]: #Because both objects access the same mutable list stored on the class.

In [296]: class Dog:
     ...: 
     ...:     def __init__(self, name):
     ...:         self.name = name
     ...:         self.tricks = []
     ...: 
     ...:     def add_trick(self, trick):
     ...:         self.tricks.append(trick)
     ...: 

In [297]: d1 = Dog("Buddy")
     ...: d2 = Dog("Miles")
     ...: 
     ...: d1.add_trick("Roll over")
     ...: d2.add_trick("Play dead")

In [298]: print(d1.tricks)
     ...: print(d2.tricks)
['Roll over']
['Play dead']

In [299]: #Now every instance has its own list.

In [300]: class Employee:
     ...: 
     ...:     def __init__(self, name, salary):
     ...:         self.name = name
     ...:         self.salary = salary
     ...: 
     ...:     def login(self):
     ...:         return f"{self.name} logged in"
     ...: 

In [301]: class Developer(Employee):
     ...:     def write_code(self):
     ...:         print("Developer writing code")
     ...: 

In [302]: class Manager(Employee):
     ...:     def meeting(self):
     ...:         print("Mananger is conducting meetings")
     ...: 

In [303]: dev= Developer("Shivendra","5LPA")

In [304]: man=Manager("Chandesh","30LPA")

In [305]: dev.login()
Out[305]: 'Shivendra logged in'

In [306]: dev.write_code()
Developer writing code

In [307]: man.login()
Out[307]: 'Chandesh logged in'

In [308]: man.meeting()
Mananger is conducting meetings

In [309]: class Animal:
     ...:     def eat(self):
     ...:         return "Eating"
     ...: 
     ...: 
     ...: class Dog(Animal):
     ...:     pass
     ...: 
     ...: 
     ...: d = Dog()

In [310]: d.eat()
Out[310]: 'Eating'

In [311]: Dog.__mro__
Out[311]: (__main__.Dog, __main__.Animal, object)

In [312]: isinstance(d,Dog)
Out[312]: True

In [313]: isinstance(d,Animal)
Out[313]: True

In [314]: issubclass(Dog,Animal)
Out[314]: True

In [315]: issubclass(Animal,Dog)
Out[315]: False

In [316]: class Dog:
     ...: 
     ...:     def __init__(self, name, age):
     ...:         self.name = name
     ...:         self.age = age
     ...: 
     ...:     def speak(self, sound):
     ...:         return f"{self.name} says {sound}"
     ...: 

In [317]: class Jack(Dog):
  Cell In[317], line 1
    class Jack(Dog):
                    ^
_IncompleteInputError: incomplete input


In [318]: class Jack(Dog):
     ...:     def speak(self, sound="Arf"):
     ...:         return super().speak(sound)
     ...: 

In [319]: miles=Jack("Miles",4)

In [320]: miles.speak()
Out[320]: 'Miles says Arf'

In [321]: class A:
     ...:     def show(self)
  Cell In[321], line 2
    def show(self)
                  ^
SyntaxError: expected ':'


In [322]: class A:
     ...:     def show(self):
     ...:         print("A")
     ...: 

In [323]: class B(A):
     ...:     def show(self):
     ...:         print("B")
     ...:         super().show()
     ...: class C(A):
     ...:     def show(self):
     ...:         print("C")
     ...:         super().show()
     ...: class D(B, C):
     ...:     def show(self):
     ...:         print("D")
     ...:         super().show()
     ...: 

In [324]: obj=D()

In [325]: obj.show()
D
B
C
A

In [326]: D.__mro__
Out[326]: (__main__.D, __main__.B, __main__.C, __main__.A, object)

In [327]: class Dog:
     ...: 
     ...:     def speak(self, sound):
     ...:         return f"{self.name} says {sound}"
     ...: 
     ...:     def __init__(self, name):
     ...:         self.name = name
     ...: 
     ...: 
     ...: class Bulldog(Dog):
     ...: 
     ...:     def speak(self, sound="Woof"):
     ...:         return f"{self.name} barks {sound}"
     ...: 
     ...: 
     ...: dog = Bulldog("Jack")
     ...: 
     ...: print(dog.speak())
Jack barks Woof

In [328]: class Parent:
     ...: 
     ...:     def greet(self):
     ...:         print("Hello from Parent")
     ...: 
     ...: 
     ...: class Child(Parent):
     ...: 
     ...:     def greet(self):
     ...:         print("Hello from Child")
     ...: 

In [329]: class Parent:
     ...: 
     ...:     def greet(self):
     ...:         print("Hello from Parent")
     ...: 
     ...: 
     ...: class Child(Parent):
     ...: 
     ...:     def greet(self):
     ...:         super().greet()
     ...:         print("Hello from Child")
     ...: 

In [330]: obj=Child()

In [331]: obj.greet().__mro__
Hello from Parent
Hello from Child
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
Cell In[331], line 1
----> 1 obj.greet().__mro__

AttributeError: 'NoneType' object has no attribute '__mro__'

In [332]: obj.__mro__
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
Cell In[332], line 1
----> 1 obj.__mro__

AttributeError: 'Child' object has no attribute '__mro__'

In [333]: obj.__mro__
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
Cell In[333], line 1
----> 1 obj.__mro__

AttributeError: 'Child' object has no attribute '__mro__'

In [334]: Child.__mro__
Out[334]: (__main__.Child, __main__.Parent, object)

In [335]: class Dog:
     ...: 
     ...:     def make_sound(self):
     ...:         return self.speak()
     ...: 
     ...: 
     ...: class Bulldog(Dog):
     ...: 
     ...:     def speak(self):
     ...:         return "Woof"
     ...: 
     ...: 
     ...: class Husky(Dog):
     ...: 
     ...:     def speak(self):
     ...:         return "Howl"
     ...: 
     ...: 
     ...: b = Bulldog()
     ...: h = Husky()
     ...: 
     ...: print(b.make_sound())
     ...: print(h.make_sound())
Woof
Howl

In [336]: class Employee:
     ...:     def __init__(self, name):
     ...:         self.name=name
     ...:         self._salary=190000
     ...:         self.__bonus=59999
     ...: 

In [337]: e=Employee("Shivendra")

In [338]: e.name
Out[338]: 'Shivendra'

In [339]: e.salary
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
Cell In[339], line 1
----> 1 e.salary

AttributeError: 'Employee' object has no attribute 'salary'

In [340]: e.Employee__bonus
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
Cell In[340], line 1
----> 1 e.Employee__bonus

AttributeError: 'Employee' object has no attribute 'Employee__bonus'

In [341]: e._Employee__bonus
Out[341]: 59999

In [342]: print(e.__dict__)
{'name': 'Shivendra', '_salary': 190000, '_Employee__bonus': 59999}

In [343]: class BankAccount:
     ...: 
     ...:     def __init__(self, owner, balance):
     ...:         self.owner = owner
     ...:         self.__balance = balance
     ...: 
     ...:     def deposit(self, amount):
     ...: 
     ...:         if amount <= 0:
     ...:             print("Invalid deposit")
     ...:             return
     ...: 
     ...:         self.__balance += amount
     ...: 
     ...:     def withdraw(self, amount):
     ...: 
     ...:         if amount <= 0:
     ...:             print("Invalid withdrawal")
     ...:             return
     ...: 
     ...:         if amount > self.__balance:
     ...:             print("Insufficient balance")
     ...:             return
     ...: 
     ...:         self.__balance -= amount
     ...: 
     ...:     def get_balance(self):
     ...:         return self.__balance
     ...: 
     ...: 
     ...: account = BankAccount("Rahul", 10000)
     ...: 
     ...: account.deposit(2000)
     ...: account.withdraw(3000)
     ...: 
     ...: print(account.get_balance())
9000

In [344]: class Employee:
     ...:     def __init__(self,salary):
     ...:         self.__salary=salary
     ...: 

In [345]: class Employee:
     ...:     def __init__(self,salary):
     ...:         self.__salary=salary
     ...: 

In [346]: class Employee:
     ...:     def __init__(self,salary):
     ...:         self.__salary=salary
     ...: 

In [347]: 

In [347]: class Employee:
     ...:     def __init__(self,salary):
     ...:         self.__salary=salary
     ...: 

In [348]: class Employee:
     ...:     def __init__(self,salary):
     ...:         self.__salary=salary
     ...:     @property
     ...:     def salary(self):
     ...:         return self.__salary
     ...: 

In [349]: class Employee:
     ...:     def __init__(self,salary):
     ...:         self.__salary=salary
     ...:     @property
     ...:     def salary(self):
     ...:         return self.__salary
     ...:     @salary.setter
     ...:     def salary(self,value):
     ...:         self.__salary=value
     ...: 

In [350]: 

In [350]: class Employee:
     ...:     def __init__(self,salary):
     ...:         self.__salary=salary
     ...:     @property
     ...:     def salary(self):
     ...:         return self.__salary
     ...:     @salary.setter
     ...:     def salary(self,value):
     ...:         self.__salary=value
     ...: 

In [351]: emp=Employee(50000)

In [352]: emp.salary
Out[352]: 50000

In [353]: emp.salary=60000

In [354]: emp.salary
Out[354]: 60000

In [355]: class Dog:
     ...: 
     ...:     def speak(self):
     ...:         return "Woof"
     ...: 
     ...: 
     ...: class Cat:
     ...: 
     ...:     def speak(self):
     ...:         return "Meow"
     ...: 
     ...: 
     ...: class Cow:
     ...: 
     ...:     def speak(self):
     ...:         return "Moo"
     ...: 
     ...: 
     ...: animals = [Dog(), Cat(), Cow()]
     ...: 
     ...: for animal in animals:
     ...:     print(animal.speak())
     ...: 
Woof
Meow
Moo

In [356]: class Parent:
     ...:     def display(self):
     ...:         print("ParentA")
     ...: 

In [357]: class ParentB:
     ...:     def display(self):
     ...:         print("ParentB")
     ...: 

In [358]: class Child(Parent, ParentB):
     ...:     def display(self):
     ...:         super().display()
     ...: 

In [359]: obj= Child()

In [360]: obj.display()
ParentA

In [361]: class Child(Parent, ParentB):
     ...:     def display(self):
     ...:         super().display()
     ...:         super().display()
     ...: 

In [362]: obj=Child()

In [363]: obj.display()
ParentA
ParentA

In [364]: Child.__mro__
Out[364]: (__main__.Child, __main__.Parent, __main__.ParentB, object)

In [365]: from abc import ABC, abstractmethod

In [366]: class Payment(ABC):
     ...:     @abstractmethod
     ...:     def pay(self,amt):
     ...:         pass
     ...: 

In [367]: class UPI(Payment):
     ...:     def pay(self,amt):
     ...:         return f"Paid Rs.{amt} via UPI"
     ...: 

In [368]: class Credit(Payment):
     ...:     def pay(self,amt):
     ...:         return f"Paid Rs.{amt} via Credit Card"
     ...: 

In [369]: upi=UPI(5000)
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[369], line 1
----> 1 upi=UPI(5000)

TypeError: UPI() takes no arguments

In [370]: upi=UPI()

In [371]: crd=Credit()

In [372]: upi.pay(1000)
Out[372]: 'Paid Rs.1000 via UPI'

In [373]: crd.pay(5000)
Out[373]: 'Paid Rs.5000 via Credit Card'

In [374]: payment=Payment()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[374], line 1
----> 1 payment=Payment()

TypeError: Can't instantiate abstract class Payment without an implementation for abstract method 'pay'

In [375]: from abc import ABC, abstractmethod
     ...: 
     ...: 
     ...: class Payment(ABC):
     ...: 
     ...:     @abstractmethod
     ...:     def pay(self, amount):
     ...:         pass
     ...: 
     ...: 
     ...: class UPI(Payment):
     ...:     pass
     ...: 
     ...: 
     ...: upi = UPI()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[375], line 15
     11 class UPI(Payment):
     12     pass
---> 15 upi = UPI()

TypeError: Can't instantiate abstract class UPI without an implementation for abstract method 'pay'

In [376]: class Payment(ABC):
     ...: 
     ...:     @abstractmethod
     ...:     def pay(self, amount):
     ...:         print("Common payment processing")
     ...: 

In [377]: payment=Payment(200)
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[377], line 1
----> 1 payment=Payment(200)

TypeError: Payment() takes no arguments

In [378]: payment=Payment()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[378], line 1
----> 1 payment=Payment()

TypeError: Can't instantiate abstract class Payment without an implementation for abstract method 'pay'

In [379]: class Payment(ABC):
     ...: 
     ...:     @abstractmethod
     ...:     def pay(self, amount):
     ...:         print("Common payment processing")
     ...: 

In [380]: class PY(Payment):
     ...:     def pay(self,amt):
     ...:         super().pay(amt)
     ...: 

In [381]: p=PY()

In [382]: p.pay
Out[382]: <bound method PY.pay of <__main__.PY object at 0x106df1160>>

In [383]: ppay()
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
Cell In[383], line 1
----> 1 ppay()

NameError: name 'ppay' is not defined

In [384]: p.pay()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[384], line 1
----> 1 p.pay()

TypeError: PY.pay() missing 1 required positional argument: 'amt'

In [385]: p.pay(4000)
Common payment processing

In [386]: from abc import ABC, abstractmethod

In [387]: class Employee(ABC):
     ...:     def __init__(self, name,emp_id,salary):
     ...:         self.name=name
     ...:         self.emp_id=emp_id
     ...:         self.__salary=salary
     ...:     @property
     ...:     def salary(self):
     ...:         return self.__salary
     ...:     @salary.setter
     ...:     def salary(self,value):
     ...:         if(value<0):
     ...:             raise ValueError("Salary cannot be negative")
     ...:         self.__salary=value
     ...:     def display(self):
     ...:         return (
     ...:           f"Name : {self.name},"
     ...:           f"Employee id : {self.name},"
     ...:           f"Salary: {self.salary}"
     ...:         )
     ...:     @abstractmethod
     ...:     def work:
     ...:         pass
  Cell In[387], line 21
    def work:
            ^
SyntaxError: expected '('


In [388]: class Employee(ABC):
     ...:     def __init__(self, name,emp_id,salary):
     ...:         self.name=name
     ...:         self.emp_id=emp_id
     ...:         self.__salary=salary
     ...:     @property
     ...:     def salary(self):
     ...:         return self.__salary
     ...:     @salary.setter
     ...:     def salary(self,value):
     ...:         if(value<0):
     ...:             raise ValueError("Salary cannot be negative")
     ...:         self.__salary=value
     ...:     def display(self):
     ...:         return (
     ...:           f"Name : {self.name},"
     ...:           f"Employee id : {self.name},"
     ...:           f"Salary: {self.salary}"
     ...:         )
     ...:     @abstractmethod
     ...:     def work():
     ...:         pass
     ...: 

In [389]: class Employee(ABC):
     ...: 
     ...:     company = "Contify"
     ...: 
     ...:     def __init__(self, name, employee_id, salary):
     ...:         self.name = name
     ...:         self.employee_id = employee_id
     ...:         self.__salary = salary
     ...: 
     ...:     # Encapsulation
     ...:     @property
     ...:     def salary(self):
     ...:         return self.__salary
     ...: 
     ...:     @salary.setter
     ...:     def salary(self, value):
     ...:         if value < 0:
     ...:             raise ValueError("Salary cannot be negative")
     ...:         self.__salary = value
     ...: 
     ...:     def display_details(self):
     ...:         return (
     ...:             f"Name: {self.name}, "
     ...:             f"ID: {self.employee_id}, "
     ...:             f"Salary: {self.salary}"
     ...:         )
     ...: 
     ...:     # Abstract method
     ...:     @abstractmethod
     ...:     def work(self):
     ...:         pass
     ...: 

In [390]: class Developer(Employee):
     ...: 
     ...:     def __init__(self, name, employee_id, salary, language):
     ...:         super().__init__(name, employee_id, salary)
     ...:         self.language = language
     ...: 
     ...:     # Method overriding
     ...:     def work(self):
     ...:         return f"{self.name} writes {self.language} code"
     ...: 
     ...: 
     ...: class Manager(Employee):
     ...: 
     ...:     def __init__(self, name, employee_id, salary, team_size):
     ...:         super().__init__(name, employee_id, salary)
     ...:         self.team_size = team_size
     ...: 
     ...:     # Method overriding
     ...:     def work(self):
     ...:         return f"{self.name} manages {self.team_size} employees"
     ...: 

In [391]: employees = [
     ...:     Developer("Rahul", 101, 60000, "Python"),
     ...:     Manager("Amit", 102, 90000, 8)
     ...: ])
  Cell In[391], line 4
    ])
     ^
SyntaxError: unmatched ')'


In [392]: employees = [
     ...:     Developer("Rahul", 101, 60000, "Python"),
     ...:     Manager("Amit", 102, 90000, 8)
     ...: ]

In [393]: for employee in employees:
     ...:     print(employee.display_details())
     ...:     print(employee.work())
     ...:     print("-------------------")
     ...: 
Name: Rahul, ID: 101, Salary: 60000
Rahul writes Python code
-------------------
Name: Amit, ID: 102, Salary: 90000
Amit manages 8 employees
-------------------

In [394]: class Animal:
     ...: 
     ...:     kingdom = "Animalia"
     ...: 
     ...:     def __init__(self, name):
     ...:         self.name = name
     ...: 
     ...:     def speak(self):
     ...:         return "Animal sound"
     ...: 
     ...: 
     ...: class Dog(Animal):
     ...: 
     ...:     def speak(self):
     ...:         return "Woof"
     ...: 
     ...: 
     ...: d = Dog("Buddy")

In [395]: type(d)
Out[395]: __main__.Dog

In [396]: d.__class__
Out[396]: __main__.Dog

In [397]: d.__dict__
Out[397]: {'name': 'Buddy'}

In [398]: Dog.__dict__
Out[398]: 
mappingproxy({'__module__': '__main__',
              '__firstlineno__': 12,
              'speak': <function __main__.Dog.speak(self)>,
              '__static_attributes__': (),
              '__doc__': None})

In [399]: Dog.__bases__
Out[399]: (__main__.Animal,)

In [400]: Dog.__mro__
Out[400]: (__main__.Dog, __main__.Animal, object)

In [401]: isinstance(d, Animal)
Out[401]: True

In [402]: issubclass(Dog, Animal)
Out[402]: True

In [403]: d.speak
Out[403]: <bound method Dog.speak of <__main__.Dog object at 0x106df2660>>

In [404]: Dog.speak
Out[404]: <function __main__.Dog.speak(self)>

In [405]: Animal.speak(d)
Out[405]: 'Animal sound'

In [406]: 

'''