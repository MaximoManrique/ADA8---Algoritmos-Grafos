# Algoritmo de Warshall para encontrar
# la Clausura Transitiva (conectividad)

class Warshall:
    def __init__(self, numero_de_vertices):
        self.V = numero_de_vertices
        self.graph = [[0 for column in range(numero_de_vertices)]
                      for row in range(numero_de_vertices)]

    def imprimir_solucion(self, reach):
        print("Matriz de Clausura Transitiva (conectividad):")
        print("(Muestra si se puede llegar del nodo 'i' al nodo 'j')")
        print("  ", end="")
        for i in range(self.V):
            print("%3d" % i, end=" ")
        print("\n" + "-" * (3 * self.V + 3))

        for i in range(self.V):
            print("%d|" % i, end=" ")
            for j in range(self.V):
                print("%3d" % reach[i][j], end=" ")
            print()

    def warshall(self):
        # reach[][] será la matriz de salida
        # Inicializar la matriz de solución igual que la matriz del grafo
        reach = list(map(lambda i: list(map(lambda j: j, i)), self.graph))

        # Convertir a 1s las conexiones directas y diagonales
        for i in range(self.V):
            for j in range(self.V):
                if i == j:
                    reach[i][j] = 1
                elif reach[i][j] > 0: # Si hay conexión (peso > 0)
                    reach[i][j] = 1

        """
        Añadir todos los vértices uno por uno al conjunto de
        vértices intermedios.
        """
        for k in range(self.V):
            # Elegir todos los vértices como origen
            for i in range(self.V):
                # Elegir todos los vértices como destino
                for j in range(self.V):
                    # Si el vértice k está en el camino de i a j,
                    # entonces marcar que se puede llegar de i a j
                    reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])

        self.imprimir_solucion(reach)

# --- Ejemplo de Uso ---
if __name__ == "__main__":
    g = Warshall(4)

    # Grafo de ejemplo (0 = sin conexión, 1 = conexión)
    # Es un grafo dirigido
    g.graph = [
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
        [1, 0, 0, 0]  # Hay un ciclo 0->1->2->3->0
    ]
    
    # Grafo de ejemplo 2 (para probar conectividad indirecta)
    # 0 -> 1
    # 1 -> 2
    # 3 -> 0
    g2 = Warshall(4)
    g2.graph = [
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 0], # Nodo 2 no va a ningún lado
        [1, 0, 0, 0]
    ]

    print("--- Ejecutando Algoritmo de Warshall ---")
    print("\nEjemplo 1 (con ciclo):")
    g.warshall()
    
    print("\nEjemplo 2 (sin ciclo completo):")
    print("(Debería mostrar que 3 puede llegar a 2, pero 2 no puede llegar a 3)")
    g2.warshall()