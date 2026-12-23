# Simple calculator for exercise
# 15 Dec 2026

def operator() :
	match op :
		case '+' :
			print(num1, " + ", num2, " = ", num1 + num2)
		case '-' :
			print(num1, " - ", num2, " = ", num1 - num2)
		case '*' :
			print(num1, " * ", num2, " = ", num1 * num2)
		case '/' :
			if num2 == 0 :
				print("Error : tidak terdefinisi!")
			else :
				print(num1, " / ", num2, " = ", num1 / num2)
		case _:
			print("Error : operator tidak tersedia!")

num1, op, num2 = input("> ").split()

num1 = float(num1)
num2 = float(num2)

operator()