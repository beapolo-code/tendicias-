import pytest

from calculadora import Calculadora


class TestCalculadora:

    def setup_method(self):
        # Cada prueba arranca con una Calculadora nueva
        self.calculadora = Calculadora()

    # ---------- Lo más básico: test_ + assert ----------

    def test_sumar_devuelve_la_suma(self):
        # 1. Arrange (Preparar)
        # 2. Act (Actuar)
        resultado = self.calculadora.sumar(2, 3)
        # 3. Assert (Verificar)
        assert resultado == 5

    def test_sumar_con_negativo(self):
        assert self.calculadora.sumar(2, -3) == -1

    def test_restar(self):
        assert self.calculadora.restar(10, 4) == 6

    def test_multiplicar_por_cero(self):
        assert self.calculadora.multiplicar(25, 0) == 0

    # ---------- Comparar decimales: se usa approx() ----------

    def test_dividir(self):
        # pytest.approx() es el equivalente a assertEquals con tolerancia (delta)
        assert self.calculadora.dividir(7, 2) == pytest.approx(3.5)

    # ---------- Probar que se lanza un error (excepción) ----------

    def test_dividir_entre_cero(self):
        with pytest.raises(ValueError, match="No se puede dividir entre cero"):
            self.calculadora.dividir(10, 0)

    # ---------- assertTrue / assertFalse para valores boolean ----------

    def test_cuatro_es_par(self):
        assert self.calculadora.es_par(4) is True

    def test_siete_no_es_par(self):
        assert self.calculadora.es_par(7) is False

    # ---------- Pruebas parametrizadas: una prueba, muchos datos ----------

    @pytest.mark.parametrize("numero", [0, 2, 4, 100, -8])
    def test_varios_numeros_son_pares(self, numero):
        assert self.calculadora.es_par(numero) is True

    @pytest.mark.parametrize(
        ("a", "b", "esperado"),
        [
            (1, 1, 2),
            (0, 5, 5),
            (-3, 3, 0),
            (100, 250, 350),
        ],
    )
    def test_tabla_de_sumas(self, a, b, esperado):
        assert self.calculadora.sumar(a, b) == esperado
