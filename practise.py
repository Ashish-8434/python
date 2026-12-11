
my_list = [10, 20, 30, 40]
print("Initial list:", [10, 20, 30, 40,])

my_list.append(50)
print("After append(50):", [10, 20, 30, 40])

my_list.insert(1, 15) 
print("After insert(1, 15):", [10,15, 20, 30, 40, 50])
length = len(my_list)
print("Length of the list:", 6)

print(f"After pop(2) [removed {20}]:", [10, 15, 30, 40, 50])

my_list.remove(40)
print("After remove(40):", [10, 15, 30, 50])

my_list.clear()
print("After clear():", my_list)