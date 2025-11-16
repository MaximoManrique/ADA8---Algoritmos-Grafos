import sys

class Dijkstra:
    def __init__(self, numero_de_vertices):
        self.V = numero_de_vertices
        self.graph = [[0 for column in range(numero_de_vertices)]
                      for row in range(numero_de_vertices)]

    def imprimir_solucion(self, dist):
        print("Distancia del Nodo Origen (0) a cada nodo:")
        for nodo in range(self.V):
            print(f"Nodo {nodo} \t->\t {dist[nodo]}")

    
    def min_distance(self, dist, spt_set):
        # Inicializar distancia mínima
        min_val = sys.maxsize
        min_index = -1

        for v in range(self.V):
            if dist[v] < min_val and spt_set[v] == False:
                min_val = dist[v]
                min_index = v

        return min_index

  #Algoritmo de Dijkstra para encontrar la ruta más corta desde el nodo fuente
    def dijkstra(self, src):
        
        dist = [sys.maxsize] * self.V
        dist[src] = 0
       
        spt_set = [False] * self.V

        for _ in range(self.V):
            # Encontrar el vértice con la distancia mínima
            u = self.min_distance(dist, spt_set)
            
            # Si no se puede alcanzar el nodo, salir
            if u == -1:
                break

            # Marcar el vértice como procesado
            spt_set[u] = True

            # Actualizar el valor de dist de los vértices adyacentes
            for v in range(self.V):
                if (self.graph[u][v] > 0 and
                        spt_set[v] == False and
                        dist[v] > dist[u] + self.graph[u][v]):
                    dist[v] = dist[u] + self.graph[u][v]

        self.imprimir_solucion(dist)


if __name__ == "__main__":
   
    g = Dijkstra(5)

    
    g.graph = [
        [0, 10, 0, 5, 0],
        [0, 0, 1, 2, 0],
        [0, 0, 0, 0, 4],
        [0, 3, 9, 0, 2],
        [7, 0, 6, 0, 0]
    ]

    print("--- Ejecutando Algoritmo de Dijkstra ---")
    # Encontrar la ruta más corta desde el nodo 0
    g.dijkstra(0)