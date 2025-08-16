# finding a elemets from the list and print the position of the element

n = int(input("Enter size of list: "))
list=[]
for i in range(n):
    element = int(input("enter elements :"))
    list.append(element)
search_value = int(input("enter seaching value :"))

flag = False

for i in range(0,n):
    if(search_value == list[i]):
        print(f"VALUE FOUND at index :{i}")
        flag = True
        break
    
if not flag:
    print("value not! present")

