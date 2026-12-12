import sys
data =sys.stdin.buffer.read().split()
for i in range(0,len(data),2):
    a = int(data[i])
    b = int(data[i+1])
    print(a+b)