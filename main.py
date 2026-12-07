from database import Database
from movimiento_dao import MovimientoDAO

def mostrar_registros(registros):
    if not registros:
        print("\n[!] No hay movimientos registrados en SQLite.")
        return
    print("\n--- INVENTARIO LOCAL (SQLite) ---")
    for r in registros:
        estado = "SINCRONIZADO" if r[5] == 1 else "PENDIENTE OFFLINE"
        print(f"ID #{r[0]} | Codigo: {r[1]} | Cant: {r[2]} ({r[3]}) | Fecha: {r[4]} | [{estado}]")

def ejecutar():
    db = Database()
    dao = MovimientoDAO(db)

    while True:
        print("\n=== STOCKMANAGER - ALMACEN OFFLINE ===")
        print("1. Registrar movimiento (CREATE)")
        print("2. Consultar inventario completo (READ)")
        print("3. Actualizar cantidad de un registro (UPDATE)")
        print("4. Sincronizar pendientes con servidor central (UPDATE BATCH)")
        print("5. Eliminar un registro (DELETE)")
        print("6. Salir de la aplicacion")
        opcion = input("Selecciona una opcion: ").strip()

        if opcion == "1":
            cod = input("Codigo del producto (ej. PROD-101): ").strip()
            cant = int(input("Cantidad: ").strip())
            tipo = input("Tipo (ENTRADA / SALIDA): ").strip()
            dao.insertar(cod, cant, tipo)
            print("[OK] Movimiento guardado localmente en SQLite.")
        elif opcion == "2":
            mostrar_registros(dao.obtener_todos())
        elif opcion == "3":
            id_mov = int(input("ID del movimiento a editar: ").strip())
            nueva_cant = int(input("Nueva cantidad: ").strip())
            if dao.actualizar_cantidad(id_mov, nueva_cant):
                print("[OK] Cantidad actualizada correctamente.")
            else:
                print("[!] No se encontro ese ID.")
        elif opcion == "4":
            total = dao.sincronizar_pendientes()
            print(f"[OK] Se sincronizaron {total} registros pendientes con el servidor central.")
        elif opcion == "5":
            id_mov = int(input("ID del movimiento a eliminar: ").strip())
            if dao.eliminar(id_mov):
                print("[OK] Registro eliminado de SQLite.")
            else:
                print("[!] No se encontro ese ID.")
        elif opcion == "6":
            print("Cerrando StockManager...")
            break

if __name__ == "__main__":
    ejecutar()
