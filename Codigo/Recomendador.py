# Codigo/Recomendador.py
import requests

class ServicioProductosAPI:
    """Clase encargada de la comunicación externa con la API"""
    def __init__(self):
        self.url = "https://fakestoreapi.com/products"

    def obtener_productos(self) -> list:
        try:
            respuesta = requests.get(self.url, timeout=10)
            respuesta.raise_for_status()
            return respuesta.json()
        except requests.RequestException:
            return []


class RecomendadorProductos:
    """Clase que contiene la lógica de negocio (selección del más barato)"""
    def __init__(self, servicio_api: ServicioProductosAPI):
        self.servicio_api = servicio_api

    def recomendar_mas_barato(self) -> dict:
        productos = self.servicio_api.obtener_productos()
        
        if not productos:
            raise ValueError("No hay productos disponibles para recomendar")

        producto_mas_barato = min(productos, key=lambda p: float(p.get('price', p.get('precio', 0))))
        
        return {
            "nombre": producto_mas_barato.get('title', producto_mas_barato.get('nombre', 'Desconocido')),
            "precio": float(producto_mas_barato.get('price', producto_mas_barato.get('precio', 0)))
        }