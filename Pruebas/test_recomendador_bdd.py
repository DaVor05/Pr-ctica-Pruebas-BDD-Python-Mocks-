import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pytest_bdd import scenarios, given, when, then, parsers
from Codigo.Recomendador import ServicioProductosAPI, RecomendadorProductos

scenarios('../Features/Recomendador.feature')

@pytest.fixture
def contexto():
    class EstadoContexto:
        servicio_api = None
        recomendador = None
        productos_simulados = []
        resultado = None
    return EstadoContexto()

@given(parsers.parse('que el servicio externo tiene los productos "{lista_productos}"'))
def step_configurar_mock_productos(contexto, lista_productos, mocker):
    contexto.productos_simulados = []
    for item in lista_productos.split(','):
        nombre, precio = item.split(':')
        contexto.productos_simulados.append({"nombre": nombre, "precio": float(precio)})
    
    contexto.servicio_api = ServicioProductosAPI()
    mocker.patch.object(contexto.servicio_api, 'obtener_productos', return_value=contexto.productos_simulados)
    
    contexto.recomendador = RecomendadorProductos(contexto.servicio_api)
    

@when('solicito la recomendación del producto más barato')
def step_solicitar_recomendacion_mock(contexto):
    contexto.resultado = contexto.recomendador.recomendar_mas_barato()

@then(parsers.parse('el producto recomendado debe ser "{nombre}" con un precio de {precio}'))
def step_verificar_recomendacion_mock(contexto, nombre, precio):
    assert contexto.resultado["nombre"] == nombre
    assert abs(contexto.resultado["precio"] - float(precio)) < 0.01


@given('que tengo acceso a la API real de productos en internet')
def step_configurar_api_real(contexto):
    contexto.servicio_api = ServicioProductosAPI()
    contexto.recomendador = RecomendadorProductos(contexto.servicio_api)

@when('solicito la recomendación del producto más barato del catálogo real')
def step_solicitar_recomendacion_real(contexto):
    contexto.resultado = contexto.recomendador.recomendar_mas_barato()

@then('el sistema debe retornar un producto válido con nombre y precio mayor a cero')
def step_verificar_producto_real(contexto):
    assert contexto.resultado is not None
    assert "nombre" in contexto.resultado
    assert contexto.resultado["precio"] > 0
    print(f"\n[API Real] Recomendación exitosa: {contexto.resultado['nombre']} (${contexto.resultado['precio']})")