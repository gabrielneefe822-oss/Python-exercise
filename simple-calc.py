# Simple calculator for exercise.
# 15 Dec 2026, 24 Dec 2026.

import sys
import os

# Fungsi untuk mengkalkulasikan perintah input
def calculating(num1, op,num2) :
	hasil = None
	match op :
		case '+' :
			hasil = num1 + num2
			print(f"{num1} + {num2} = {hasil}")
		case '-' :
			hasil = num1 - num2
			print(f"{num1} - {num2} = {hasil}")
		case '*' :
			hasil = num1 * num2
			print(f"{num1} * {num2} = {hasil}")
		case '/' :
			if num2 == 0 :
				print("Error : tidak terdefinisi!")
			else :
				hasil = num1 / num2
				print(f"{num1} / {num2} = {hasil}")
		case _:
			print("Error : operator tidak tersedia!")
	return hasil # hasil dari kalkulasi yang dikirim keluar fungsi.

while True:
	expressions = input("> ") # menyatukan operasi matematika menjadi 1 string.
	if expressions == 'q':
		print("Goodbye!")
		break
	elif expressions == 'c':
		os.system("clear")
		continue


	op = None

	for simbol in "+-*/": # logika untuk memecah operator.
		if simbol in expressions:
			op = simbol

	if op is None:
		print("Error: kamu harus memberi operator!")
		# sys.exit() # Ignore it!
		continue

	# membuat input optional (boleh pakai spasi dan tidak).
	num1, num2 = expressions.split(op)

	# mengklasifikasikan tipe data vvv
	if '.' in num1:
		num1 = float(num1)
	else:
		num1 = int(num1)
	if '.' in num2:
		num2 = float(num2)
	else:
		num2 = int(num2)

	keluaran = calculating(num1, op, num2) # nilai "return hasil" yang ditangkap variabel keluaran.