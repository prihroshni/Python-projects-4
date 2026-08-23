no = 50 

#total no = 100 
# A grade = 91-100
# B grade = 81-90 
# C grade = 71-80
# D grade = 60-70
# F grade = 0-59

if(no >= 91):
    print("A")
elif(no <= 90 and no >=81):
    print("B")
elif(no <= 80 and no >=71):
    print("C")
elif(no <= 70 and no >=60):
    print("D")
elif(no <= 59 and no >= 0):
    print("D")
else:
    print("wrong number")
