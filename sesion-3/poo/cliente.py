class Cliente:
    def __init__(self, nombre, saldo):
        self.nombre = nombre
        self.saldo = saldo

    def comprar(self, monto):
        if self.saldo >= monto:
            self.saldo = self.saldo - monto # Estamos restando el saldo actual
            print("Compra realizada con éxito.")
        else:
            print("Saldo insuficiente para realizar la compra.")

cliente_1 = Cliente("Henry", 1500)
print(f"Saldo inicial es de: {cliente_1.saldo}")
cliente_1.comprar(600) # Se realizó una comprar por 600 y va a restar el saldo inicial
print(f"Saldo final es de: {cliente_1.saldo}")