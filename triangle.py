

'''def tri(line):
    for i in range(line): print("*" *i)
tri(8)'''

'''def tri(line):
    for i in range(line,0,1):
     print("*" *i)
 
tri(8)'''

'''def tri(line):
    
    for i in range(line): 
        for j in range(i):
            print("*" ,end=" ")
        print(end="\n")    
tri(8)'''

'''def tri(line):
 for i in range(line): 
    for j in range(line-i):
         print(" " , end=" ")
    for k in range(i):
        print("*" , end=" ")    
    print(end="\n")
tri(8)'''

'''def tri(line):
  for i in range(line): 
    for j in range(line,i,-1):
         print(" " , end=" ")
    for k in range(i):
        print(" " , end=" ")    
    print(end="\n")
tri(8)'''

n = 10

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()