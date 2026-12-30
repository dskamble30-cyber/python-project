'''def bijlivibhag(otp):
    match otp:
        case 1:
            vibhag = "aaptkalin"
        case 2:
            vibhag = "chori chakari"
        case 3:
            vibhag = "complaint"abaye dabaye")
        case 4:
            vibhag = "bill"
        case _:
            vibhag = "phir se correct otp do"  
    return vibhag
print(bijlivibhag(3))''' 

def bijlivibhag():
    otp = int(input("kya samasya hai"))
    match otp:
        case 1:
            vibhag = "aaptkalin"
            chokasi = input("agar individual issue hai to 'A' dabaye varna mohalle ke liye 'B' dabaye")
            #vibhag = "individual issue" if chokasi.upper()  ==  'a' else "pure mohalle ka problem"
            if chokasi.upper() == 'A':
                vibhag = 'individual issue'
            elif chokasi.upper() == 'B':
                vibhag = "pure mohalle ka problem" 
            else :
                vibhag = "phir se correct otp do" 
                bijlivibhag()               
        case 2:
            vibhag = "chori chakari"
        case 3:
            vibhag = "complaint"
        case 4:
            vibhag = "bill"
        case _:
         print("phir se correct otp do-1")  
         vibhag = "phir se correct otp do"  
         bijlivibhag()
    return vibhag
print(bijlivibhag())


'''def bijlivibhag(otp):
    vibhag = "individual issue" if otp =='a'else "pure mohalle ka problem"
    return vibhag
print(bijlivibhag("b"))'''