# Password Validator
# 18 Dec 2026

import pwinput # Library untuk menyamarkan input

def ketentuan(): 
	print("Syarat dan ketentuan password : ")
	print(" - Minimal 8 karakter ")
	print(" - harus memiliki : angka ")
	print("                    huruf besar ")
	print("                    huruf kecil ")

ketentuan()

# password = input("Passwd : ") # Variabel input Password
password = pwinput.pwinput(prompt="Passwd: ", mask="*") # Passwd: ********

def validator(password): 
	ada_angka = any(angka.isdigit() for angka in password) # variabel yg mengecek apakah ada angka
	huruf_besar = any(huruf.isupper() for huruf in password) # mengecek huruf besar
	huruf_kecil = any(huruf.islower() for huruf in password) # mengecek huruf kecil

	if len(password) >= 8 : # mengecek karakter password (line 6)
		if ada_angka : # mengecek angka di passwd
			if huruf_besar : # mengecek huruf besar di passwd
				if huruf_kecil : # mengecek huruf kecil di passwd
					# print(keberhasilan)
					print("Berhasil, silahkan Masuk!")
				else :
					print("password harus memiliki huruf <KECIL>")
			else :
				print("password harus memiliki huruf <BESAR>")
		else :
			print("password kurang <angka>")
	else :
		print("Minimal <8> karakter!")

validator(password)
# validator("Berhasil! silahkan masuk")