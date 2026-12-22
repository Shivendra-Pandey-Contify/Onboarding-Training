'''In [90]: import threading

In [91]: def task
  Cell In[91], line 1
    def task
            ^
SyntaxError: expected '('


In [92]: def task():
    ...:     print("Executing task")
    ...: 

In [93]: t1=threading.Thread(target=task)

In [94]: t2=threading.Thread(target=task)

In [95]: t1.start()
Executing task

In [96]: t2.start()
Executing task

In [97]: def task1():
    ...:     print("Task 1 Started")
    ...:     time.sleep(2)
    ...:     print("Task 1 Finished")
    ...: 

In [98]: def task2():
    ...:     print("Task 2 Started")
    ...:     time.sleep(2)
    ...:     print("Task 2 Finished")
    ...: 

In [99]: t1=threading.Thread(target=task1)

In [100]: t2=threading.Thread(target=task2)

In [101]: a
Out[101]: ['101', '202', '303']

In [102]: t1.sleep()
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
Cell In[102], line 1
----> 1 t1.sleep()

AttributeError: 'Thread' object has no attribute 'sleep'

In [103]: t1.start()
     ...: t2.start()
Task 1 Started
Task 2 Started

Task 2 Finished
Task 1 Finished
In [104]: t1.join()
     ...: t2.join()

In [105]: print("Main finished")
Main finished

In [106]: t1 = threading.Thread(target=task1)
     ...: t2 = threading.Thread(target=task2)
     ...: 
     ...: t1.start()
     ...: t2.start()
     ...: 
     ...: t1.join()
     ...: t2.join()
     ...: 
     ...: print("Main finished")
Task 1 Started
Task 2 Started
Task 1 Finished
Task 2 Finished
Main finished

In [107]: t1.start()
---------------------------------------------------------------------------
RuntimeError                              Traceback (most recent call last)
Cell In[107], line 1
----> 1 t1.start()

File /opt/miniconda3/lib/python3.13/threading.py:967, in Thread.start(self)
    964     raise RuntimeError("thread.__init__() not called")
    966 if self._started.is_set():
--> 967     raise RuntimeError("threads can only be started once")
    969 with _active_limbo_lock:
    970     _limbo[self] = self

RuntimeError: threads can only be started once

In [108]: import threading
     ...: 
     ...: def display(name, age):
     ...:     print(name, age)
     ...: 
     ...: t = threading.Thread(
     ...:     target=display,
     ...:     args=("Alice", 25)
     ...: )
     ...: 
     ...: t.start()
     ...: t.join()
Alice 25

In [109]: t = threading.Thread(
     ...:     target=display,
     ...:     kwargs={"name": "Bob", "age": 30}
     ...: )
     ...: 
     ...: t.start()
     ...: t.join()
Bob 30

In [110]: balance=100

In [111]: def withdraw(amount):
     ...:     global balance
     ...:     current=balance
     ...:     time.sleep(0.1)
     ...:     balance=current-amount
     ...: 

In [112]: t1=threading.Thread(target=withdraw,args=(30,))

In [113]: t2=threading.Thread(target=withdraw,args=(50,))

In [114]: t1.start()
     ...: t2.start()
     ...: 
     ...: t1.join()
     ...: t2.join()
     ...: 
     ...: print(balance)
70

In [115]: #above example was of race-condition

In [116]: balance=100

In [117]: lock=threading.Lock()

In [118]: def withdraw(amount):
     ...:     global balance
     ...:     with lock:
     ...:         current=balance
     ...:         time.sleep(0.1)
     ...:         balance=current-amount
     ...: 

In [119]: t1=threading.Thread(target=withdraw,args=(30,))

In [120]: t2=threading.Thread(target=withdraw,args=(50,))

In [121]: t1.start()
     ...: t2.start()
     ...: 
     ...: t1.join()
     ...: t2.join()
     ...: 
     ...: print(balance)
20

In [122]: lock = threading.Lock()

In [123]: lock.acquire()
Out[123]: True

In [124]: lock.acquire()

   

In [2]: import threading
   ...: import time
   ...: 
   ...: sem = threading.Semaphore(3)
   ...: 
   ...: def worker(n):
   ...:     with sem:
   ...:         print(f"Worker {n} entered")
   ...:         time.sleep(2)
   ...:         print(f"Worker {n} exited")
   ...: 
   ...: threads = [
   ...:     threading.Thread(target=worker, args=(i,))
   ...:     for i in range(6)
   ...: ]
   ...: 
   ...: for t in threads:
   ...:     t.start()
   ...: 
   ...: for t in threads:
   ...:     t.join()
   ...: 
Worker 0 entered
Worker 1 entered
Worker 2 entered
Worker 0 exited
Worker 1 exited
Worker 2 exited
Worker 3 entered
Worker 4 entered
Worker 5 entered
Worker 5 exited
Worker 3 exited
Worker 4 exited

In [3]: event= threading.Event()

In [4]: def worker():
   ...:     print("Worker waiting")
   ...:     event.wait()
   ...:     print("Worker recieved signal")
   ...: 

In [5]: t=threading.Thread(target=worker)

In [6]: t.start()
Worker waiting

In [7]: time.sleep(2)

In [8]: event.set()

Worker recieved signal
In [9]: t.join()

In [10]: import threading
    ...: 
    ...: barrier = threading.Barrier(3)
    ...: 
    ...: def worker(n):
    ...:     print(f"Worker {n} reached barrier")
    ...:     barrier.wait()
    ...:     print(f"Worker {n} continued")
    ...: 
    ...: threads = [
    ...:     threading.Thread(target=worker, args=(i,))
    ...:     for i in range(3)
    ...: ]
    ...: 
    ...: for t in threads:
    ...:     t.start()
    ...: 
    ...: for t in threads:
    ...:     t.join()
    ...: 
Worker 0 reached barrier
Worker 1 reached barrier
Worker 2 reached barrier
Worker 2 continued
Worker 0 continued
Worker 1 continued

In [11]: import threading
    ...: 
    ...: def calculate():
    ...:     total = 0
    ...: 
    ...:     for i in range(10_000_000):
    ...:         total += i
    ...: 
    ...: t1 = threading.Thread(target=calculate)
    ...: t2 = threading.Thread(target=calculate)
    ...: 
    ...: t1.start()
    ...: t2.start()
    ...: 
    ...: t1.join()
    ...: t2.join()

In [12]: from concurrent.futures import ThreadPoolExecutor
    ...: import time
    ...: 
    ...: def download(n):
    ...:     time.sleep(2)
    ...:     return f"Download {n} completed"
    ...: 
    ...: with ThreadPoolExecutor(max_workers=3) as executor:
    ...:     results = executor.map(download, [1, 2, 3, 4, 5])
    ...: 
    ...:     for result in results:
    ...:         print(result)
    ...: 
Download 1 completed
Download 2 completed
Download 3 completed
Download 4 completed
Download 5 completed

In [13]: from concurrent.futures import ThreadPoolExecutor
    ...: 
    ...: def square(n):
    ...:     return n * n
    ...: 
    ...: with ThreadPoolExecutor(max_workers=2) as executor:
    ...:     future = executor.submit(square, 5)
    ...: 
    ...:     print(future.result())
    ...: 
25

In [14]: import multiprocessing

In [15]: def task():
    ...:     print("Task executing")
    ...: 

In [16]: if __name__ == "__main__":
    ...:     p1=multiprocessing.Process(target=task)
    ...:     p2=multiprocessing.Process(target=task)
    ...:     p1.start()
    ...:     p2.start()
    ...:     p1.join()
    ...:     p2.join()
    ...: 
Traceback (most recent call last):
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=6, pipe_handle=8)
                                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 1, in <module>
    from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=6, pipe_handle=10)
                                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 122, in spawn_main
    exitcode = _main(fd, parent_sentinel)
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 122, in spawn_main
    exitcode = _main(fd, parent_sentinel)
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 132, in _main
    self = reduction.pickle.load(from_parent)
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 132, in _main
    self = reduction.pickle.load(from_parent)
AttributeError: Can't get attribute 'task' on <module '__main__' (<class '_frozen_importlib.BuiltinImporter'>)>
AttributeError: Can't get attribute 'task' on <module '__main__' (<class '_frozen_importlib.BuiltinImporter'>)>

In [17]: import multiprocessing
    ...: 
    ...: def task():
    ...:     print("Task executing")
    ...: 
    ...: if __name__ == "__main__":
    ...:     p1 = multiprocessing.Process(target=task)
    ...:     p2 = multiprocessing.Process(target=task)
    ...: 
    ...:     p1.start()
    ...:     p2.start()
    ...: 
    ...:     p1.join()
    ...:     p2.join()
    ...: 
Traceback (most recent call last):
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=6, pipe_handle=9)
                                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 1, in <module>
    from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=6, pipe_handle=11)
                                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 122, in spawn_main
    exitcode = _main(fd, parent_sentinel)
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 132, in _main
    self = reduction.pickle.load(from_parent)
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 122, in spawn_main
    eAttributeError: Can't get attribute 'task' on <module '__main__' (<class '_frozen_importlib.BuiltinImporter'>)>
xitcode = _main(fd, parent_sentinel)
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 132, in _main
    self = reduction.pickle.load(from_parent)
AttributeError: Can't get attribute 'task' on <module '__main__' (<class '_frozen_importlib.BuiltinImporter'>)>

In [18]: import multiprocessing as mp
    ...: 
    ...: print(mp.get_all_start_methods())
    ...: print(mp.get_start_method())
['spawn', 'fork', 'forkserver']
spawn

In [19]: async def greet():
    ...:     print("Hello")
    ...: 
    ...: result = greet()
    ...: 
    ...: print(result)
<coroutine object greet at 0x1078be980>

In [20]: asyncio.run(result)
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
Cell In[20], line 1
----> 1 asyncio.run(result)

NameError: name 'asyncio' is not defined

In [21]: import asyncio

In [22]: asyncio.run(result)
Hello

In [23]: async def greet():
    ...:     print("Hello")
    ...:     await asyncio.sleep(1)
    ...:     print("Welcome")
    ...: 

In [24]: asyncio.run(greet())
Hello
Welcome

In [25]: import asyncio
    ...: 
    ...: async def task1():
    ...:     print("Task 1 started")
    ...:     await asyncio.sleep(2)
    ...:     print("Task 1 finished")
    ...: 
    ...: async def task2():
    ...:     print("Task 2 started")
    ...:     await asyncio.sleep(1)
    ...:     print("Task 2 finished")
    ...: 
    ...: async def main():
    ...:     await asyncio.gather(task1(), task2())
    ...: 
    ...: asyncio.run(main())
Task 1 started
Task 2 started
Task 2 finished
Task 1 finished

In [26]: import asyncio
    ...: 
    ...: async def task(n):
    ...:     await asyncio.sleep(n)
    ...:     return n
    ...: 
    ...: async def main():
    ...:     results = await asyncio.gather(
    ...:         task(2),
    ...:         task(1),
    ...:         task(3)
    ...:     )
    ...: 
    ...:     print(results)
    ...: 
    ...: asyncio.run(main())
[2, 1, 3]

In [27]: import asyncio
    ...: 
    ...: async def task():
    ...:     await asyncio.sleep(2)
    ...:     print("Task completed")
    ...: 
    ...: async def main():
    ...:     t = asyncio.create_task(task())
    ...: 
    ...:     print("Main continues")
    ...: 
    ...:     await t
    ...: 
    ...: asyncio.run(main())
Main continues
Task completed

In [28]: import asyncio
    ...: 
    ...: async def worker(n):
    ...:     await asyncio.sleep(n)
    ...:     print(f"Worker {n} completed")
    ...: 
    ...: async def main():
    ...:     async with asyncio.TaskGroup() as group:
    ...:         group.create_task(worker(2))
    ...:         group.create_task(worker(1))
    ...:         group.create_task(worker(3))
    ...: 
    ...: asyncio.run(main())
Worker 1 completed
Worker 2 completed
Worker 3 completed

In [29]: import threading
    ...: 
    ...: data = []
    ...: 
    ...: def worker(value):
    ...:     data.append(value)
    ...: 
    ...: t1 = threading.Thread(target=worker, args=(10,))
    ...: t2 = threading.Thread(target=worker, args=(20,))
    ...: 
    ...: t1.start()
    ...: t2.start()
    ...: 
    ...: t1.join()
    ...: t2.join()
    ...: 
    ...: print(data)
[10, 20]

In [30]: import threading
    ...: 
    ...: def task():
    ...:     print(threading.current_thread().name)
    ...: 
    ...: t = threading.Thread(target=task, name="Worker")
    ...: 
    ...: t.run()
    ...: print("Main:", threading.current_thread().name)
    ...: 
    ...: t.start()
    ...: t.join()
MainThread
Main: MainThread
Exception in thread Worker:
Traceback (most recent call last):
  File "/opt/miniconda3/lib/python3.13/threading.py", line 991, in run
    if self._target is not None:
       ^^^^^^^^^^^^
AttributeError: 'Thread' object has no attribute '_target'. Did you mean: '_started'?

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/opt/miniconda3/lib/python3.13/threading.py", line 1041, in _bootstrap_inner
    self.run()
    ~~~~~~~~^^
  File "/opt/miniconda3/lib/python3.13/threading.py", line 996, in run
    del self._target, self._args, self._kwargs
        ^^^^^^^^^^^^
AttributeError: 'Thread' object has no attribute '_target'

In [31]: from concurrent.futures import ThreadPoolExecutor
    ...: 
    ...: def divide(a, b):
    ...:     return a / b
    ...: 
    ...: with ThreadPoolExecutor(max_workers=2) as executor:
    ...:     future = executor.submit(divide, 10, 0)
    ...: 
    ...:     try:
    ...:         print(future.result())
    ...:     except ZeroDivisionError:
    ...:         print("Exception received from worker")
    ...: 
Exception received from worker

In [32]: from multiprocessing import Process
    ...: 
    ...: number = 10
    ...: 
    ...: def change():
    ...:     global number
    ...:     number = 50
    ...:     print("Child:", number)
    ...: 
    ...: if __name__ == "__main__":
    ...:     p = Process(target=change)
    ...:     p.start()
    ...:     p.join()
    ...: 
    ...:     print("Parent:", number)
    ...: 
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=6, pipe_handle=11)
                                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 122, in spawn_main
    exitcode = _main(fd, parent_sentinel)
  File "/opt/miniconda3/lib/python3.13/multiprocessing/spawn.py", line 132, in _main
    self = reduction.pickle.load(from_parent)
AttributeError: Can't get attribute 'change' on <module '__main__' (<class '_frozen_importlib.BuiltinImporter'>)>
Parent: 10

In [33]: from multiprocessing import Queue
    ...: 
    ...: q = Queue()
    ...: 
    ...: q.put({"name": "Python", "level": "Advanced"})
    ...: 
    ...: data = q.get()
    ...: 
    ...: print(data)
{'name': 'Python', 'level': 'Advanced'}

In [34]: import threading, time
    ...: 
    ...: def worker():
    ...:     time.sleep(0.05)
    ...:     print("done")
    ...: 
    ...: t = threading.Thread(target=worker, daemon=True)
    ...: t.start()
    ...: time.sleep(0.01)
    ...: print("main end")
main end

done

'''