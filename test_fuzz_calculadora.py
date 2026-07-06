import pytest
from hypothesis import given, settings, assume
from hypothesis.strategies import floats, integers

from calculadora import sumar, restar, multiplicar, dividir

SAFE_FLOATS = floats(min_value=-1e10, max_value=1e10, allow_nan=False, allow_infinity=False)
SAFE_INTS = integers(min_value=-1_000_000, max_value=1_000_000)


# --- FUZZ: SUMAR ---

@given(a=SAFE_FLOATS, b=SAFE_FLOATS)
@settings(max_examples=500)
def test_fuzz_sumar_conmutativa(a, b):
    assert sumar(a, b) == sumar(b, a)


@given(a=SAFE_FLOATS)
@settings(max_examples=200)
def test_fuzz_sumar_identidad(a):
    assert sumar(a, 0) == a


@given(a=SAFE_INTS, b=SAFE_INTS)
@settings(max_examples=300)
def test_fuzz_sumar_enteros(a, b):
    assert sumar(a, b) == a + b


# --- FUZZ: RESTAR ---

@given(a=SAFE_FLOATS, b=SAFE_FLOATS)
@settings(max_examples=500)
def test_fuzz_restar_resultado(a, b):
    assert restar(a, b) == a - b


@given(a=SAFE_FLOATS)
@settings(max_examples=200)
def test_fuzz_restar_mismo_valor(a):
    assert restar(a, a) == 0


# --- FUZZ: MULTIPLICAR ---

@given(a=SAFE_FLOATS, b=SAFE_FLOATS)
@settings(max_examples=500)
def test_fuzz_multiplicar_conmutativa(a, b):
    assert multiplicar(a, b) == multiplicar(b, a)


@given(a=SAFE_FLOATS)
@settings(max_examples=200)
def test_fuzz_multiplicar_por_cero(a):
    assert multiplicar(a, 0) == 0


@given(a=SAFE_FLOATS)
@settings(max_examples=200)
def test_fuzz_multiplicar_por_uno(a):
    assert multiplicar(a, 1) == a


# --- FUZZ: DIVIDIR ---

@given(a=SAFE_FLOATS, b=SAFE_FLOATS)
@settings(max_examples=500)
def test_fuzz_dividir_inversa(a, b):
    assume(abs(b) > 1e-6)
    resultado = dividir(a, b)
    assert abs(resultado * b - a) < max(1e-6, abs(a) * 1e-9)


@given(a=SAFE_FLOATS)
@settings(max_examples=200)
def test_fuzz_dividir_por_uno(a):
    assert dividir(a, 1) == a


@given(a=SAFE_FLOATS)
@settings(max_examples=200)
def test_fuzz_dividir_por_cero_lanza_error(a):
    with pytest.raises(ValueError):
        dividir(a, 0)


# --- FUZZ: VALORES EXTREMOS ---

@given(a=floats(min_value=1e8, max_value=1e15, allow_nan=False, allow_infinity=False),
       b=floats(min_value=1e8, max_value=1e15, allow_nan=False, allow_infinity=False))
@settings(max_examples=200)
def test_fuzz_sumar_valores_grandes(a, b):
    resultado = sumar(a, b)
    assert isinstance(resultado, float)


@given(a=floats(min_value=-1e15, max_value=-1e8, allow_nan=False, allow_infinity=False),
       b=floats(min_value=-1e15, max_value=-1e8, allow_nan=False, allow_infinity=False))
@settings(max_examples=200)
def test_fuzz_multiplicar_negativos(a, b):
    resultado = multiplicar(a, b)
    assert resultado >= 0
