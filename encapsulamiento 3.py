#Crea una clase llamada CuentaBancaria que tenga atributos como titular, saldo y numero_cuenta. Implementa métodos para depositar y retirar dinero, asegurándote de que el saldo no se vuelva negativo.

class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo_inicial=0):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    def depositar(self, cantidad):
        """Suma una cantidad positiva al saldo."""
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito exitoso: +${cantidad}")
        else:
            print("Error: La cantidad a depositar debe ser mayor a cero.")

    def retirar(self, cantidad):
        """Resta una cantidad si hay fondos suficientes y el monto es válido."""
        if cantidad <= 0:
            print(" El monto de retiro debe ser mayor a cero.")
        elif cantidad > self.saldo:
            print(f"Fondos insuficientes")
        else:
            self.saldo -= cantidad
            print(f"Retiro exitoso: -${cantidad}")

    def mostrar_estado(self):
        print(f"\n--- Estado de Cuenta: {self.numero_cuenta} ---")
        print(f"Titular: {self.titular}")
        print(f"Saldo Actual: {self.saldo}")

mi_cuenta = CuentaBancaria("Gonzalo Gonzalez", "123", 500)

mi_cuenta.mostrar_estado()

# Hacemos un depósito
mi_cuenta.depositar(50)

# Intentamos retirar más de lo que hay
mi_cuenta.retirar(700)

# Retiramos una cantidad válida
mi_cuenta.retirar(80)

# Verificamos el saldo final
mi_cuenta.mostrar_estado()
