import pytest

from validador_texto import ValidadorTexto


class TestValidadorTexto:

    def setup_method(self):
        self.validador = ValidadorTexto()

    # ---------- Correos ----------

    def test_correo_valido(self):
        assert self.validador.es_correo_valido("ana@gmail.com") is True

    @pytest.mark.parametrize(
        "correo",
        ["anagmail.com", "ana@gmail", "@gmail.com", "ana@.com"],
    )
    def test_correos_invalidos(self, correo):
        assert self.validador.es_correo_valido(correo) is False

    @pytest.mark.parametrize("correo", [None, ""])
    def test_correo_nulo_o_vacio(self, correo):
        assert self.validador.es_correo_valido(correo) is False

    # ---------- Invertir ----------

    def test_invertir_texto(self):
        assert self.validador.invertir("hola") == "aloh"

    def test_invertir_null(self):
        assert self.validador.invertir(None) is None

    # ---------- Palíndromos ----------

    @pytest.mark.parametrize(
        "texto",
        ["oso", "Reconocer", "Anita lava la tina"],
    )
    def test_son_palindromos(self, texto):
        assert self.validador.es_palindromo(texto) is True

    def test_no_es_palindromo(self):
        assert self.validador.es_palindromo("java") is False
