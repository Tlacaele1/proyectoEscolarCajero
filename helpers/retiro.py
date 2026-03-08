#/usr/bin/python3
import time

def retiro(saldo):
	print(f"Su saldo actual es {saldo}")
	cantidadRetiro = int(input("Ingrese la cantidad que desea retirar: "))
	if cantidadRetiro > saldo:
		print("Operación no permitida: saldo insuficiente")
		time.sleep(1.5)
		return saldo
	else:
		print(f"Por favor, tome el efectivo.")
		nuevoSaldo=saldo-cantidadRetiro
		time.sleep(2)
		print(f"Ahora su saldo es {nuevoSaldo}")
		time.sleep(1)
		return nuevoSaldo

