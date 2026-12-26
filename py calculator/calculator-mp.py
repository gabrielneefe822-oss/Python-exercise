# Simple calculator for exercise.
# 15 Dec 2026, 24 Dec 2026 - 25 Dec 2026.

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

def pecah_angka(expressions) :
	tokens = []
	num = ''
	for karakter in expressions:
		if karakter in "+-*/":
			tokens.append(num)
			tokens.append(karakter)
			num = ''
		else:
			num += karakter
	tokens.append(num)
	return tokens

while True:
	print(pecah_angka("12+3*4"))

	expressions = input("> ").strip().lower() # menyatukan operasi matematika menjadi 1 string.

	if expressions == 'q':
		print("Goodbye!")  
		break
	elif expressions == 'c':
		os.system("clear")
		continue

	op = None

	for i in range(1, len(expressions)):
		if expressions[i] in "+-*/":
			op = expressions[i]
			position = i
			break

	if op is None:
		print("Error: kamu harus memberi operator!")
		continue
	try:
		# membuat input optional (boleh pakai spasi dan tidak).
		num1 = expressions[:i]
		num2 = expressions[i+1:]

		# mengklasifikasikan tipe data vvv
		if '.' in num1:
			num1 = float(num1)
		else:
			num1 = int(num1)
		if '.' in num2:
			num2 = float(num2)
		else:
			num2 = int(num2)
	except ValueError:
		print("Error : Pengalkulasian hanya menerima input angka (1+1)")
		continue

	calculating(num1, op, num2) # nilai "return hasil" yang ditangkap variabel keluaran.