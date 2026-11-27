#Arionsae McCutcheon
#Lab 5 - Exercise 4b 

student_name = input("Name:")
student_major = input("Enter your major code:")

if student_major == 'ENG':
    print ("Major: English")
    print ("Department office: Kerr Hall 201")
elif student_major == ' BIOL':
    print ("Major: Biology")
    print ("Department office: Science Bldg, Room 310 ")
elif student_major == "CSCI":
    print ("Major: Computer Science")
    print ("Department office: Sheppard Hall, Room 314")
elif student_major == "HIST":
    print ("Major: History")
    print ("Department office: Kerr Hall,114")
elif student_major == "MKT":
    print ("Major: Marketing")
    print ("Department office: Westly Hall, Room 310")
else:
    print("Major: <unknown>")
