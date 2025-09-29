from fastapi import FastAPI
from models.models import Pedido
from managers.pedidosManager import PedidosManager

manager = PedidosManager()

@app.get("/obtener_pedidos")
def obtener_pedidos():
    return manager.obtener_pedidos()

@app.get("/obtener_pedido/{id}")
def obtener_pedido(id: int):
    return manager.obtener_pedido(id)

@app.get("/obtener_pedido_por_cliente/{cliente_id}")
def obtener_pedido_cliente(cliente_id: int):
    return manager.obtener_pedido_por_cliente(cliente_id)

@app.post("/crear_pedido")
def crear_pedido(pedido: Pedido):
    return manager.crear_pedido(pedido.cliente_id, pedido.producto_id, pedido.cantidad)