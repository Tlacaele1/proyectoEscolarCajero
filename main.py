#/usr/bin/python

from helpers.menu import menu
from helpers.generarSaldo import generarSaldo
from helpers.autenticacion import autenticacion
from helpers.retiro import retiro
from helpers.deposito import deposito
import sys
import time

if __name__ == "__main__":
	saldo = generarSaldo()
	autenticacion()
	while True:
		menu()
		opcionElegida=input("Ingrese el número de la opción elegida:\n")
		opcionesValidas = ["1", "2", "3", "4"]
		if opcionElegida not in opcionesValidas:
			print(f"Operación no reconocida")
		elif opcionElegida ==  "1":
			saldo=retiro(saldo)
		elif opcionElegida == "2":
			saldo=deposito(saldo)
		elif opcionElegida == "3":
			print(f"Su saldo actual es {saldo}")
			time.sleep(1)
		elif opcionElegida == "4":
			print(f"¡Hasta pronto!")
			sys.exit(1)