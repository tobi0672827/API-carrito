from DBManager import DBManager

class ProductosManager:
    def _init_(self):
        self.manager = DBManager()

    def obtener_todos(self):
        self.manager.cursor.execute("SELECT * FROM producto")
        return [dict(row) for row in self.db.cursor.fetchall()]

    def obtener_por_id(self, producto_id: int):
        self.manager.cursor.execute("SELECT * FROM producto WHERE id = %s", (producto_id,))
        row = self.manager.cursor.fetchone()
        return dict(row) if row else None

    def crear(self, nombre: str, precio: float, cantidad: int):
        self.manager.cursor.execute(
            "INSERT INTO producto (nombre, precio, cantidad) VALUES (%s, %s, %s)",
            (nombre, precio, cantidad)
        )
        self.manager.connection.commit()
        return {"mensaje": "Producto creado"}

    def eliminar(self, producto_id: int):
        self.manager.cursor.execute("DELETE FROM producto WHERE id = %s", (producto_id,))
        self.manager.connection.commit()
        return {"mensaje": "Producto eliminado"}