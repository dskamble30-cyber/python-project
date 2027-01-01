def victor(uno):
    if uno == 1: 
        return 1 
    return uno * victor(uno-1)
    
print(victor(5))    

def victor(uno):
    if uno == 1 or uno==0: 
        return 1 
    return uno * victor(uno-1)
    
print(victor(0))    

