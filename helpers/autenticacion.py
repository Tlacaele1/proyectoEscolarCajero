#/usr/bin/python3

import sys

def autenticacion():
	try:
		NIP=int(input(f"Ingrese su NIP\n"))
		if len(str(NIP)) != 4:
			print("NIP incorrecto")
			sys.exit(1)
	except Exception as e:
		print("Error: el NIP debe ser un número de cuatro dígitos.")
		print("Por seguridad la operación terminará.")
		sys.exit(1)

