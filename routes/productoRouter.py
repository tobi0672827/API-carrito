from fastapi import FastAPI
from models.models import Producto
from managers.productoManager import ProductosManager

manager = ProductosManager()

@app.get("/obtener_productos")
def obtener_productos():
    return manager.obtener_productos()

@app.post("/crear_producto")
def crear_producto(producto: Producto):
    return manager.crear_producto(producto.nombre, producto.precio, producto.cantidad)