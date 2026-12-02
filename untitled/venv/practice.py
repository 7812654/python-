x = int(input())
y = int(input())
a = x // y #整除
b = x % y  #取余
print(a,b,sep=" ")
c = x / y  #非整除
print('%.2f'%c)