from estructuras.arbol_bst import ArbolBST
from estructuras.cola import cola
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.pila import pila
from estructuras.tabla_hash import tablahash
from servicios.gestor_domiruta import GestorDomiRuta
from servicios.directorio_clientes import DirectorioClientes


def prueba_lista_enlazada() -> None:
    lista: ListaEnlazada[int] = ListaEnlazada()
    assert lista.esta_vacia() is True
    assert len(lista) == 0

    lista.insertar_final(10)
    lista.insertar_inicio(5)
    lista.insertar_final(20)
    assert len(lista) == 3
    assert lista.obtener(0) == 5
    assert lista.obtener(1) == 10
    assert lista.obtener(2) == 20
    assert lista.buscar(10) == 1
    assert lista.buscar(99) == -1

    lista.eliminar(10)
    assert len(lista) == 2
    assert lista.buscar(10) == -1

def prueba_cola_prioridad() -> None:
    fila: cola[str] = cola()
    fila.encolar("Primero")
    fila.encolar("Segundo")
    assert fila.frente() == "Primero"
    assert fila.desencolar() == "Primero"
    assert fila.desencolar() == "Segundo"
    assert fila.esta_vacia() is True

    prioridad: ColaPrioridad[str] = ColaPrioridad()
    prioridad.encolar("Normal 1", urgente=False)
    prioridad.encolar("Urgente 1", urgente=True)
    prioridad.encolar("Normal 2", urgente=False)
    prioridad.encolar("Urgente 2", urgente=True)

    assert prioridad.desencolar() == "Urgente 1"
    assert prioridad.desencolar() == "Urgente 2"
    assert prioridad.desencolar() == "Normal 1"
    assert prioridad.desencolar() == "Normal 2"
    assert prioridad.esta_vacia() is True

def prueba_pila_hash_bst_y_directorio() -> None:
    pila_prueba: pila[str] = pila()
    pila_prueba.apilar("Acción 1")
    pila_prueba.apilar("Acción 2")
    assert pila_prueba.cima() == "Acción 2"
    assert pila_prueba.desapilar() == "Acción 2"
    assert pila_prueba.desapilar() == "Acción 1"

    tabla: tablahash[str, int] = tablahash()
    tabla.insertar("C1", 100)
    tabla.insertar("C2", 200)
    assert tabla.contiene("C1") is True
    assert tabla.obtener("C2") == 200
    tabla.eliminar("C1")
    assert tabla.contiene("C1") is False

    arbol: ArbolBST[int, str] = ArbolBST()
    arbol.insertar(20, "Veinte")
    arbol.insertar(10, "Diez")
    arbol.insertar(30, "Treinta")
    assert arbol.buscar(10) == "Diez"
    recorrido = arbol.recorrido_inorden()
    nodo_1 = recorrido.cabeza
    nodo_2 = nodo_1.siguiente if nodo_1 is not None else None
    nodo_3 = nodo_2.siguiente if nodo_2 is not None else None
    assert nodo_1 is not None and nodo_1.dato.clave == 10
    assert nodo_2 is not None and nodo_2.dato.clave == 20
    assert nodo_3 is not None and nodo_3.dato.clave == 30
    assert nodo_3.siguiente is None

    rango = arbol.buscar_rango(10, 25)
    r_1 = rango.cabeza
    r_2 = r_1.siguiente if r_1 is not None else None
    assert r_1 is not None and r_1.dato.clave == 10
    assert r_2 is not None and r_2.dato.clave == 20
    assert r_2.siguiente is None

    directorio: DirectorioClientes[str, str] = DirectorioClientes()
    directorio.registrar_cliente("002", "Ana")
    directorio.registrar_cliente("001", "Luis")
    assert directorio.buscar_cliente("001") == "Luis"
    clientes = directorio.listar_ordenado()
    c_1 = clientes.cabeza
    c_2 = c_1.siguiente if c_1 is not None else None
    assert c_1 is not None and c_1.dato == "Luis"
    assert c_2 is not None and c_2.dato == "Ana"
    assert c_2.siguiente is None

def prueba_gestor() -> None:
    gestor: GestorDomiRuta[str] = GestorDomiRuta()
    gestor.registrar_elemento("P1", "Pedido Normal", urgente=False)
    gestor.registrar_elemento("P2", "Pedido Urgente", urgente=True)
    assert gestor.buscar_por_codigo("P2") == "Pedido Urgente"
    assert gestor.atender_siguiente() == "Pedido Urgente"
    ultima = gestor.ultima_operacion()
    assert ultima is not None and ultima.accion == "atender"


def ejecutar_todas_las_pruebas() -> None:
    prueba_lista_enlazada()
    prueba_cola_prioridad()
    prueba_pila_hash_bst_y_directorio()
    prueba_gestor()
    print("Todas las pruebas de DomiRuta pasaron con éxito.")


if __name__ == "__main__":
    ejecutar_todas_las_pruebas()