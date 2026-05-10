#student = ("Mahes" , "SDE full stack" , "20 years industry exp" , 30)

student = "Mahes" , "SDE full stack" , "20 years industry exp" , 30 #packing

print(student[0])
print(student[1])
print(student[2])
print(student[3])

#student[3] = 40

college = "algorithems", student

#print(college)

tuple_with_single_data = "Mahesh",

student1 = "Mahes" , "SDE full stack" , "20 years industry exp" , 30 
name , course , exp , age = student1  #un-pack

print(name)
print(course)
print(exp)
print(age)

#student.count() it takes one qrgument
#student.index("mahesh")

colleges = "SVIT" , "REC" , "PES" , "RV" , "KLE" , "SVIT"
count = colleges.count("SVIT")
print(f"count of students from SVIT = {count}")
