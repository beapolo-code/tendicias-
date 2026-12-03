class Calculadora:
    """EJEMPLO 1: Una calculadora sencilla (versión Python)."""

    def sumar(self, a: int, b: int) -> int:
        return a + b

    def restar(self, a: int, b: int) -> int:
        return a - b

    def multiplicar(self, a: int, b: int) -> int:
        return a * b

    def dividir(self, a: int, b: int) -> float:
        if b == 0:
            raise ValueError("No se puede dividir entre cero")
        return a / b

    def es_par(self, numero: int) -> bool:
        return numero % 2 == 0
