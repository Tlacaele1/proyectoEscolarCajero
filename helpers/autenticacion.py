#/usr/bin/python3

import sys

def autenticacion():
	NIP=int(input(f"Ingrese su NIP\n"))
	if len(str(NIP)) != 4:
		print("NIP incorrecto")
		sys.exit(1)

