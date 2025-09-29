from fastapi import FastAPI
from models.models import Cliente
from clienteManager import ClientesManager

manager = ClientesManager()

@app.get("/obtener_clientes")
def obtener_clientes():
    return manager.obtener_clientes()

@app.get("/obtener_cliente/{id}")
def obtener_cliente(id: int):
    return manager.obtener_cliente(id)

@app.post("/crear_cliente")
def crear_cliente(cliente: Cliente):
    return manager.crear_cliente(cliente.nombre)

@app.put("/modificar_cliente/{id}")
def modificar_cliente(id: int, cliente: Cliente):
    return manager.modificar_cliente(id, cliente.nombre)

@app.delete("/eliminar_cliente/{id}")
def eliminar_cliente(id: int):
    return manager.eliminar_cliente(id)