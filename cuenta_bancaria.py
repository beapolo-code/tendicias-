class CuentaBancaria:
    """EJEMPLO 3: Una cuenta bancaria con estado (saldo)."""

    def __init__(self, titular: str, saldo_inicial: float):
        if saldo_inicial < 0:
            raise ValueError("El saldo inicial no puede ser negativo")
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, monto: float) -> None:
        if monto <= 0:
            raise ValueError("El monto a depositar debe ser mayor a cero")
        self.saldo += monto

    def retirar(self, monto: float) -> None:
        if monto <= 0:
            raise ValueError("El monto a retirar debe ser mayor a cero")
        if monto > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= monto

    def get_saldo(self) -> float:
        return self.saldo

    def get_titular(self) -> str:
        return self.titular
