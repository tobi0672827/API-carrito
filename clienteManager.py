from DBManager import DBManager
from models.models import Cliente

class ClientesManager:
    def __init__(self):
        self.manager = DBManager()

    def obtener_clientes(self):
        res = self.manager.cursor.execute("SELECT * FROM cliente").fetchall()
        return [dict(row) for row in res]

    def obtener_cliente_por_id(self, id: int):
        res = self.manager.cursor.execute("SELECT * FROM cliente WHERE id = %s", (id,)).fetchone()
        return dict(res) if res else None

    def crear_cliente(self, cliente: Cliente):
        self.manager.cursor.execute("INSERT INTO cliente (nombre) VALUES (%s)", (Cliente.nombre))
        self.manager.connection.commit()
        return {"Cliente creado"}

    def modificar_cliente(self, id: int, nombre: str):
        self.manager.cursor.execute("UPDATE cliente SET nombre = ? WHERE id = %s", (nombre, id))
        self.manager.connection.commit()
        return {"mensaje": "Cliente modificado"}

    def eliminar_cliente(self, id: int):
        self.manager.cursor.execute("DELETE FROM cliente WHERE id = %s", (id,))
        self.manager.connection.commit()
        return {"mensaje": "Cliente eliminado"}