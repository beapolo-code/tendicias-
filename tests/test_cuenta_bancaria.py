import pytest

from cuenta_bancaria import CuentaBancaria


class TestCuentaBancaria:

    def setup_method(self):
        # Cada prueba empieza con una cuenta nueva de $100
        self.cuenta = CuentaBancaria("María", 100.0)

    def test_crear_cuenta(self):
        # assertAll: verificamos varias cosas a la vez
        assert self.cuenta.get_titular() == "María"
        assert self.cuenta.get_saldo() == pytest.approx(100.0)

    def test_saldo_inicial_negativo(self):
        with pytest.raises(ValueError):
            CuentaBancaria("Pedro", -50)


class TestDepositos:

    def setup_method(self):
        self.cuenta = CuentaBancaria("María", 100.0)

    def test_deposito_aumenta_saldo(self):
        self.cuenta.depositar(50)
        assert self.cuenta.get_saldo() == pytest.approx(150.0)

    def test_deposito_cero(self):
        with pytest.raises(ValueError):
            self.cuenta.depositar(0)


class TestRetiros:

    def setup_method(self):
        self.cuenta = CuentaBancaria("María", 100.0)

    def test_retiro_disminuye_saldo(self):
        self.cuenta.retirar(30)
        assert self.cuenta.get_saldo() == pytest.approx(70.0)

    def test_retirar_todo(self):
        self.cuenta.retirar(100)
        assert self.cuenta.get_saldo() == pytest.approx(0.0)

    def test_retiro_sin_saldo(self):
        with pytest.raises(ValueError, match="Saldo insuficiente"):
            self.cuenta.retirar(500)

        # El saldo no cambia
        assert self.cuenta.get_saldo() == pytest.approx(100.0)
