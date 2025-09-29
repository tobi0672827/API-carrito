from DBManager import DBManager

class PedidosManager:
    def _init_(self):
        self.manager = DBManager()

    def obtener_todos(self):
        self.manager.cursor.execute("""
        SELECT pedido.id, cliente.nombre AS cliente, producto.nombre AS producto, pedido.cantidad
        FROM pedido
        JOIN cliente ON pedido.cliente_id = cliente.id
        JOIN producto ON pedido.producto_id = producto.id
        """)
        return [dict(row) for row in self.manager.cursor.fetchall()]

    def obtener_por_id(self, pedido_id: int):
        self.manager.cursor.execute("""
        SELECT pedido.id, cliente.nombre AS cliente, producto.nombre AS producto, pedido.cantidad
        FROM pedido
        JOIN cliente ON pedido.cliente_id = cliente.id
        JOIN producto ON pedido.producto_id = producto.id
        WHERE pedido.id = ?
        """, (pedido_id,))
        row = self.manager.cursor.fetchone()
        return dict(row) if row else None

    def crear(self, cliente_id: int, producto_id: int, cantidad: int):
        self.manager.cursor.execute(
            "INSERT INTO pedido (cliente_id, producto_id, cantidad) VALUES (%s, %s, %s)",
            (cliente_id, producto_id, cantidad)
        )
        self.manager.connection.commit()
        return {"mensaje": "Pedido creado"}

    def eliminar(self, pedido_id: int):
        self.manager.cursor.execute("DELETE FROM pedido WHERE id = %s", (pedido_id,))
        self.manager.connection.commit()
        return {"mensaje": "Pedido eliminado"}