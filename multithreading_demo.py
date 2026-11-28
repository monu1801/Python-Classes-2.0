
# multi threading and multi processing 
# excution thread >> todo : read more  about it

# single thread
import time
import threading

start = time.perf_counter()

def test_func():
    print("function start")
    print("sleep for 2 second")
    time.sleep(2)
    print("done with sleeping")

# calling the function in single threading
test_func()
test_func()

# calling the function in multi threadinng manner

t1 = threading.Thread(target=test_func)
t2 = threading.Thread(target=test_func)

t1.start()
t2.start()

t1.join()  # in order to first execute the threas and then execution of main program
t2.join()

end = time.perf_counter()
print(f"function takes {end-start} second to run")

#  ------------------- 2 --------------------------

import time
import threading

start = time.perf_counter()

def test_func():
    print("function start")
    print("sleep for 2 second")
    time.sleep(2)
    print("done with sleeping")

threads = []

for i in range(10):
    t = threading.Thread(target = test_func)
    t.start()
    threads.append(t)

for thread in threads:
    thread.join()

end = time.perf_counter()

print(f"function takes {end-start} seconds to run")

# --------------------- 3 ------------------------

import time
import threading

start = time.perf_counter()

def test_func(seconds):
    print("function start")
    print("sleep for 2 seconds")
    time.sleep(2)
    print("done with sleeping")

threads = []

for i in range(10):
    t = threading.Thread(target=test_func, args=[2])
    t.start()
    threads.append(t)

for thread in threads:
    thread.join()

end = time.perf_counter()

print(f"function takes {end-start} seconds to run")

# ----------------------- 4 ---------------------------

import multiprocessing
import time

start = time.perf_counter()

def test_func():
    print("do something")
    print("sleep for 1 sec")
    time.sleep(1)
    print("done with sleeping")
    
p1 = multiprocessing.Process(target=test_func)
p2 = multiprocessing.Process(target=test_func)

p1.start()
p2.start()

p1.join()
p2.join()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

# ------------------------- 5 ----------------------------

import time
import threading
import urllib.request

start = time.perf_counter()

url_list = [
    'https://github.com/itsfoss/text-files/blob/master/agatha_complete.txt',
    'https://github.com/itsfoss/text-files/blob/master/agatha.txt',
    'https://github.com/itsfoss/text-files/blob/master/sample_log_file.txt',
    'https://github.com/itsfoss/text-files/blob/master/sherlock.txt'
]

data_list = ["data1.txt", "data2.txt", "data3.txt", "data4.txt"]

def file_download(url, filename):
    urllib.request.urlretrieve(url, filename)
    
threads = []
    
for i in range(len(url_list)):
    t = threading.Thread(target=file_download, args=(url_list[i], data_list[i]))
    t.start()
    threads.append(t)
    
for thread in threads:
    thread.join()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

# ----------------------- 6 ------------------------------

start = time.perf_counter()

shared_counter = 0
counter_lock = threading.Lock()

def increment_shared_counter(x):
    global shared_counter
    with counter_lock:
        shared_counter = shared_counter + 1
        print(f"Thread {x}: incremented shared counter to {shared_counter}")
        time.sleep(1)
        
threads = [threading.Thread(target=increment_shared_counter, args=(i,)) for i in [1, 2, 3, 4, 5, 6]]

for thread in threads:
    thread.start()
    
for thread in threads:
    thread.join()
    
end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")




