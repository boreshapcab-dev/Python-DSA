student_list_empty = {}

#syntax varaible_name_dictonary[ key ] = value
student_list_empty[1] = "ramesh"

students_list = {'123' : "Mahesh", '124' : "sanat" , '125' : "ram"}

print(student_list_empty)
print(students_list)

name = students_list.get('123')
print(name)

student_name1 = students_list.pop('124')
print(students_list)

print(students_list.keys)

print(students_list.values)

print(students_list.clear)

print(students_list)