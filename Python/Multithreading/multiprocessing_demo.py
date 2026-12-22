'''
import multiprocessing

def task():
    print("Task executing")

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task)
    p2 = multiprocessing.Process(target=task)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Both processes completed")'''
'''
from multiprocessing import Process
import os
def worker():
    print("Child PID:", os.getpid())

if __name__ == "__main__":
    p=Process(target=worker)
    p.start()
    p.join()
    print("Main PID:", os.getpid())


from multiprocessing import Process
number= 10

def change():
    global number
    number=50
    print("Child Process Number :", number)

if __name__ =="__main__":
    p=Process(target=change)
    p.start()
    p.join()

    print("Main Process Number :", number)



from multiprocessing import Process, Queue

def worker(q):
    q.put("Hello from child")

if __name__ == "__main__":
    q = Queue()

    p = Process(target=worker, args=(q,))
    p.start()

    print(q.get())

    p.join()

from multiprocessing import Process, Pipe

def worker(conn):
    conn.send("Hello parent")
    conn.close()

if __name__ == "__main__":
    parent_conn, child_conn = Pipe()

    p = Process(target=worker, args=(child_conn,))
    p.start()

    print(parent_conn.recv())

    p.join()
    parent_conn.close()


from multiprocessing import Pool

def square(n):
    return n * n

if __name__ == "__main__":

    with Pool(processes=4) as pool:
        results = pool.map(square, [1, 2, 3, 4, 5])

        print(results) '''