from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_domiruta import GestorDomiRuta

def mostrar_menu() -> None:
    print("\n=== DomiRuta - Menu Principal ===") 
    print("1. Registrar cliente") 
    print("2. Buscar cliente por codigo") 
    print("3. Listar clientes ordenados") 
    print("4. Registrar pedido/elemento en cola de prioridad") 
    print("5. Atender siguiente elemento") 
    print("6. Ver ultima operacion") 
    print("7. Salir")

def pausar() -> None:
    input("\nPresiona Enter para volver al menu.")

def ejecutar() -> None:
    directorio: DirectorioClientes[str, str] = DirectorioClientes()
    gestor: GestorDomiRuta[str] = GestorDomiRuta()

    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            codigo = input("Codigo del cliente: ").strip()
            nombre = input("Nombre o datos del cliente: ").strip()
            if codigo and nombre:
                directorio.registrar_cliente(codigo, nombre)
                print("Cliente registrado correctamente.")
            else:
                print("Cliente no encontrado.")
            pausar()

        elif opcion == "2":
            codigo = input("Codigo a buscar: ").strip()
            encontrado = directorio.buscar_cliente(codigo)
            if encontrado is not None:
                print(f"Cliente encontrado: {encontrado}")
            else:
                print("Cliente no encontrado.")
            pausar()

        elif opcion == "3":
            clientes = directorio.listar_ordenado()
            if not clientes:
                print("No hay clientes registrados")
            else:
                print("Clientes ordenados por codigo:")
                clientes = directorio.listar_ordenado()
                actual = clientes.cabeza
                while actual is not None:
                    # Si actual.dato ya es un objeto Cliente, usa actual.dato.codigo y actual.dato.nombre
                    if hasattr(actual.dato, "codigo") and hasattr(actual.dato, "nombre"):
                        print(f"Codigo: {actual.dato.codigo} - {actual.dato.nombre}")
                    else:
                        print(f"Cliente: {actual.dato}")
                    actual = actual.siguiente
            pausar()

        elif opcion == "4":
            codigo = input("Codigo del pedido/elemento: ").strip()
            descripcion = input("Descripcion: ").strip()
            es_urgente = input("Es urgente? (S/N): ").strip().lower() == "s"
            if codigo and descripcion:
                gestor.registrar_elemento(codigo, descripcion, urgente=es_urgente)
                print("Elemento registrado y enviado a la cola de prioridad.")
            else:
                print("Codigo y descripcion son obligatorios")
            pausar()

        elif opcion == "5":
            try:
                atendido = gestor.atender_siguiente()
                print(f"Atendiendo: {atendido}")
            except IndexError:
                print("No hay elementos pendientes por atender.")
            pausar()

        elif opcion == "6":
            ultima = gestor.ultima_operacion()
            if ultima is None:
                print("Aun no hay operaciones registradas")
            elif ultima.accion == "atender":
                print(f"Ultima operacion -> accion: {ultima.accion}, elemento: {ultima.elemento}")
            else:
                print(
                    f"Ultima operacion -> accion: {ultima.accion}, "
                    f"codigo: {ultima.codigo}, urgente: {ultima.urgente}, elemento: {ultima.elemento}"
        )
            pausar()
            
        elif opcion == "7":
            print("saliendo de DomiRuta...")
            break

        else:
            print("Opcion no valida, intenta de nuevo")

if __name__ == "__main__":
    ejecutar()
