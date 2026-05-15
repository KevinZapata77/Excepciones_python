# Ejemplo de creación y uso de una excepción personalizada

class SaldoInsuficienteError(Exception):
    pass


def retirar_dinero(saldo, valor):
    if valor > saldo:
        raise SaldoInsuficienteError("No tiene saldo suficiente para realizar el retiro.")

    return saldo - valor


try:
    saldo_actual = 100000
    valor_retiro = int(input("Ingrese el valor a retirar: "))

    nuevo_saldo = retirar_dinero(saldo_actual, valor_retiro)
    print(f"Retiro exitoso. Nuevo saldo: {nuevo_saldo}")

except ValueError:
    print("Error: debe ingresar un valor numérico.")

except SaldoInsuficienteError as error:
    print(f"Error personalizado: {error}")
