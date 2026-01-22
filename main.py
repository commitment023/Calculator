import sys

expression = input("Enter expression: ")
if expression.startswith("-"):
    expression = "0" + expression

temp_number_buffer = ""
temp_list = []

for char in expression:
    if char in "+-*/":
        if temp_number_buffer == "":
            print("Invalid input at the start")
            sys.exit()
        temp_list.append(temp_number_buffer)
        temp_list.append(char)
        temp_number_buffer = ""
    else:
        temp_number_buffer += char

if temp_number_buffer:
  temp_list.append(temp_number_buffer)

for i in range(0, len(temp_list), 2):
    try:
        temp_list[i] = float(temp_list[i])
    except ValueError:
        print(f"Invalid input {temp_list[i]}")
        sys.exit()

i = 0
result = 0
while i < len(temp_list):
    if temp_list[i] == "*" or temp_list[i] == "/":
        num1 = temp_list[i-1]
        operator = temp_list[i]
        num2 = temp_list[i+1]
        if operator == "*":
            result = num1 * num2
        else:
            if num2 == 0:
                print("Cant divide by zero")
                sys.exit()
            result = num1 / num2
        temp_list[i-1] = result
        del temp_list[i]
        del temp_list[i]
        i -= 1
    i += 1

result = temp_list[0]
for i in range(1, len(temp_list), 2):
    if temp_list[i] == "+":
        result += temp_list[i+1]
    if temp_list[i] == "-":
        result -= temp_list[i+1]

print(result)
