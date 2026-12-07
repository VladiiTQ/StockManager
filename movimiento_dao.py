from datetime import datetime
from database import Database

class MovimientoDAO:
    def __init__(self, db: Database):
        self.db = db

    def insertar(self, codigo_producto: str, cantidad: int, tipo_movimiento: str):
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sql = """
            INSERT INTO movimientos_inventario (codigo_producto, cantidad, tipo_movimiento, fecha, sincronizado)
            VALUES (?, ?, ?, ?, 0)
        """
        with self.db.conectar() as conn:
            conn.execute(sql, (codigo_producto.upper(), cantidad, tipo_movimiento.upper(), fecha_actual))

    def obtener_todos(self):
        sql = "SELECT id, codigo_producto, cantidad, tipo_movimiento, fecha, sincronizado FROM movimientos_inventario ORDER BY id DESC"
        with self.db.conectar() as conn:
            return conn.execute(sql).fetchall()

    def obtener_pendientes(self):
        sql = "SELECT id, codigo_producto, cantidad, tipo_movimiento, fecha FROM movimientos_inventario WHERE sincronizado = 0"
        with self.db.conectar() as conn:
            return conn.execute(sql).fetchall()

    def actualizar_cantidad(self, id_movimiento: int, nueva_cantidad: int):
        sql = "UPDATE movimientos_inventario SET cantidad = ? WHERE id = ?"
        with self.db.conectar() as conn:
            cursor = conn.execute(sql, (nueva_cantidad, id_movimiento))
            return cursor.rowcount > 0

    def sincronizar_pendientes(self):
        sql = "UPDATE movimientos_inventario SET sincronizado = 1 WHERE sincronizado = 0"
        with self.db.conectar() as conn:
            cursor = conn.execute(sql)
            return cursor.rowcount

    def eliminar(self, id_movimiento: int):
        sql = "DELETE FROM movimientos_inventario WHERE id = ?"
        with self.db.conectar() as conn:
            cursor = conn.execute(sql, (id_movimiento,))
            return cursor.rowcount > 0
