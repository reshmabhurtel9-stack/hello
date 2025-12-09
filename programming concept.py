student_name_list={'ram': 980809,'shyam':1234}
student_name_list['ram'] = 55
print(student_name_list)

student_name_list={'ram':980809,'shyam':1234}
student_name_list.pop('ram')
print(student_name_list)

student_name_list={'ram':980809,'hari':98098,'shyam':1234}
result=dict(sorted(student_name_list.items()))
print(result)


items=[3,5,7,9,11,13]
x=items.pop(4)
items.insert(1,x)
items.append(x)
print(items)


first_set={23,42,65,57,78,83,29}
second_set={57,83,29,67,73,43,48}
common=first_set.interscetion(second_set)
first_set =first_set -common 
print("common:",common)
print("first_set after removing common elements:",first_set)
  