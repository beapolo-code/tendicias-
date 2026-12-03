# Documentación de las pruebas unitarias en Python (pytest)
# Equivalente al taller de JUnit del que venían.

## ¿Qué es una prueba unitaria?

Es un pequeño programa que verifica automáticamente que **una unidad de código**
(normalmente un método) hace lo que debe. Si mañana cambias el código y rompes algo,
la prueba falla y te avisa.

## Estructura del proyecto

```
pruebas-unitarias-python/
├── calculadora.py          <- CÓDIGO REAL (misma lógica que el Java)
├── validador_texto.py      <- CÓDIGO REAL
├── cuenta_bancaria.py      <- CÓDIGO REAL
├── conftest.py             <- Hace que la carpeta del proyecto esté en el path
└── tests/
    ├── test_calculadora.py
    ├── test_validador_texto.py
    └── test_cuenta_bancaria.py
```

## Cómo ejecutarlo

1. Tener Python 3 instalado.
2. Instalar el framework de pruebas:

```bash
pip install pytest
```

3. Ejecutar las pruebas desde la carpeta `pruebas-unitarias-python`:

```bash
pytest
```

o bien:

```bash
python -m pytest
```

## Orden recomendado para estudiar

1. **test_calculadora.py** → `test_`, patrón AAA, `assert`, `pytest.approx`,
   `pytest.raises`, pruebas parametrizadas.
2. **test_validador_texto.py** → probar casos límite: `None`, vacío, datos inválidos.
3. **test_cuenta_bancaria.py** → `setup_method` (equivalente a `@BeforeEach`),
   agrupación con clases de prueba, varios asserts.

## Chuleta pytest vs JUnit

| Herramienta (pytest)          | Para qué sirve                     | Equivalente JUnit |
|-------------------------------|------------------------------------|-------------------|
| `test_*`                       | Marca un método como prueba       | `@Test`           |
| `setup_method`                | Se ejecuta antes de cada prueba  | `@BeforeEach`     |
| `@pytest.mark.parametrize`   | Una prueba con varios datos       | `@ParameterizedTest` + `@ValueSource`/`@CsvSource` |
| `assert resultado == esperado`| Comparar valores                   | `assertEquals`    |
| `pytest.approx(valor)`       | Comparar decimales con tolerancia | `assertEquals(esperado, real, delta)` |
| `pytest.raises(Excepcion, ...)`| Verificar que se lanza un error | `assertThrows`    |
| `assertTrue` / `assertFalse` | Verificar condiciones booleanas   | `assertTrue/False`|
| `assertIsNone` / `assertIsNotNone` | Verificar nulos             | `assertNull`      |

## Ejercicio: hacer fallar una prueba

Cambia en `calculadora.py` el `+` por `-` en `sumar` y ejecuta `pytest`.
Verás qué pruebas fallan y el mensaje `assert 5 == -1`.
¡Así es como las pruebas te protegen!

## Errores comunes

- Olvidar el prefijo `test_` en los archivos o métodos.
- Mezclar `assert` con condiciones que siempre se cumplen.
- No usar `pytest.approx` al comparar decimales (ej. divisiones).
- No usar `pytest.raises` cuando esperas una excepción.
