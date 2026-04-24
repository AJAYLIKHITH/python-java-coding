import time
#time.rime()
def While():
    i=0
    while i<100:
        i=i+1

st=time.time()
While()
print(time.time()-st)
#time.sleep()
def sleep():
    for i in range(11):
        if i==10:
            print("takes 10 sec to print 10")
            time.sleep(10)
            print(i)
        else:
            print(i)

sleep()
#strftime()
import time
t=time.localtime()
format_time=time.strftime("%y-%m-%d %H:%M:%S",t)
print(format_time)