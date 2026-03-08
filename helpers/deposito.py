#/usr/bin/python3
import time

def deposito(saldo):
	try:	
		print(f"Su saldo actual es {saldo}.")
		deposito=int(input(f"Ingrese la cantidad que quiere depositar: "))
		time.sleep(1.5)
		nuevoSaldo= saldo + deposito
		print(f"Su saldo ahora es: {nuevoSaldo}")
		time.sleep(1)
		return nuevoSaldo
	except Exception as e:
		print("Ha ocurrido un error: asegúrese de que el depósito sea un número entero.")
		time.sleep(2)
		return saldo
