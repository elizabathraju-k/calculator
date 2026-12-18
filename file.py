



import datetime
x=datetime.datetime.now()
print(x)

import datetime
x=datetime.datetime(2025,1,1)
print(x)

import datetime
x=datetime.datetime.now()
print(x.strftime("%a"))

import datetime
x=datetime.datetime.now()
print(x.strftime("%A"))

import datetime
x=datetime.datetime.now()
print(x.strftime('%w'))

import time
current_time=time.time()
print("Current timestamp: ",current_time)

import time
curr=time.ctime(1750307194.392421)
print("Current time: ",curr)

import time
time.sleep(10)
print("Hi")