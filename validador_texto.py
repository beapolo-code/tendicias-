class ValidadorTexto:
    """EJEMPLO 2: Validaciones de texto comunes (versión Python)."""

    def es_correo_valido(self, correo: str) -> bool:
        if correo is None or correo.strip() == "":
            return False
        pos_arroba = correo.find("@")
        return pos_arroba > 0 and correo.find(".", pos_arroba) > pos_arroba + 1

    def invertir(self, texto: str) -> str:
        if texto is None:
            return None
        return texto[::-1]

    def es_palindromo(self, texto: str) -> bool:
        if texto is None:
            return False
        limpio = texto.replace(" ", "").lower()
        return limpio == self.invertir(limpio)
