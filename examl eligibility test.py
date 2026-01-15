print("exam eligibility test")
print("please answer the required details")
n=str(input("any medical reasons?enter Y or N"))
A=(input("Enter Attendance percentage"))
if n=="Y":
   print("Allowed")
else:
      if A>=75:
         print("Allowed")
      else:
         print("not Allowed")
   
