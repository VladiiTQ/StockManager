import sqlite3

class Database:
    def __init__(self, db_name="stockmanager.db"):
        self.db_name = db_name
        self.inicializar_tabla()

    def conectar(self):
        conexion = sqlite3.connect(self.db_name)
        conexion.execute("PRAGMA journal_mode=WAL;")
        return conexion

    def inicializar_tabla(self):
        with self.conectar() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS movimientos_inventario (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigo_producto TEXT NOT NULL,
                    cantidad INTEGER NOT NULL,
                    tipo_movimiento TEXT NOT NULL,
                    fecha TEXT NOT NULL,
                    sincronizado INTEGER DEFAULT 0
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_codigo_producto
                ON movimientos_inventario (codigo_producto)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_sincronizado
                ON movimientos_inventario (sincronizado)
            """)
