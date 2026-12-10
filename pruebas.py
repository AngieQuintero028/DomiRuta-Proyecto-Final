from estructuras.arbol_bst import ArbolBST
from estructuras.cola import cola
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.pila import pila
from estructuras.tabla_hash import tablahash
from servicios.gestor_domiruta import GestorDomiRuta
from estructuras.directorio_clientes import DirectorioClientes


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
    assert [clave for clave, _ in arbol.recorrido_inorden()] == [10, 20, 30]
    assert [clave for clave, _ in arbol.buscar_rango(10, 25)] == [10, 20]

    directorio: DirectorioClientes[str, str] = DirectorioClientes()
    directorio.registrar_cliente("002", "Ana")
    directorio.registrar_cliente("001", "Luis")
    assert directorio.buscar_cliente("001") == "Luis"
    assert [clave for clave, _ in directorio.listar_ordenado()] == ["001", "002"]

def prueba_gestor() -> None:
    gestor: GestorDomiRuta[str] = GestorDomiRuta()
    gestor.registrar_elemento("P1", "Pedido Normal", urgente=False)
    gestor.registrar_elemento("P2", "Pedido Urgente", urgente=True)
    assert gestor.buscar_por_codigo("P2") == "Pedido Urgente"
    assert gestor.atender_siguiente() == "Pedido Urgente"
    assert gestor.ultima_operacion()["accion"] == "atender"


def ejecutar_todas_las_pruebas() -> None:
    prueba_lista_enlazada()
    prueba_cola_prioridad()
    prueba_pila_hash_bst_y_directorio()
    prueba_gestor()
    print("Todas las pruebas de DomiRuta pasaron con éxito.")


if __name__ == "__main__":
    ejecutar_todas_las_pruebas()