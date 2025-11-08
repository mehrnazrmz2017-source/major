print("Multiplication Table Program")
while True:
user_input = input("Enter a number : ") 
user_input2= input("max number you want tp see:")   
try:
number = int(user_input)
max_num=int(user_input2)   
if number < 0:
print("bye bye")
break 
# نمایش جدول ضرب ساده
print(f"Table for {number}:")
for i in range(1 ,max_num+1):
print(f"{number} × {i} = {number * i}")         
except ValueError:
print(f"'{user_input}' is not a number! Please try again.")
# اینجا continue اجرا می‌شود
continue