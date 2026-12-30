'''def goolu(num):
    fact = 1
    while num>0:
        fact = fact * num  #5,20,60,120,120
        num = num-1  #4,3,2,1,0
    return fact   
print(goolu(5)) 
'''

'''def goolu(num):
    fact = 1
    for i in range(0, num, 1):
        fact = fact * num  #5,20,60,120,120
        num = num-1  #4,3,2,1,0
    return fact   
print(goolu(6))
'''

def goolu(num):
    fact = 1
    for i in range(0, num, 1):
        fact = fact * i #5,20,60,120,120
        num = num-1  #4,3,2,1,0
    return fact   
print(goolu(6))

def goolu(num):
    fact = 1
    for i in range(1, num+1, 1):
        fact = fact * i #5,20,60,120,120
        num = num-1  #4,3,2,1,0
    return fact   
print(goolu(5))


