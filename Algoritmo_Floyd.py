
V = 4


INF = 99999

#
def imprimir_solucion(dist):
    print("Matriz de distancias más cortas entre todos los pares de nodos:")
    for i in range(V):
        for j in range(V):
            if dist[i][j] == INF:
                print("%7s" % "INF", end=" ")
            else:
                print("%7d" % dist[i][j], end=" ")
        print()

def floyd_warshall(graph):
    
    dist = list(map(lambda i: list(map(lambda j: j, i)), graph))

    
    for k in range(V):
        
        for i in range(V):
            
            for j in range(V):
                
                dist[i][j] = min(dist[i][j],
                                 dist[i][k] + dist[k][j]
                                 )
    
    # Imprimir la solución
    imprimir_solucion(dist)

if __name__ == "__main__":
    
    grafo = [
        [0, 5, INF, 10],
        [INF, 0, 3, INF],
        [INF, INF, 0, 1],
        [INF, INF, INF, 0]
    ]
    
    print("--- Ejecutando Algoritmo de Floyd-Warshall ---")
    print("Matriz inicial del grafo (INF = Sin conexión):")
    imprimir_solucion(grafo)
    print("\nCalculando rutas más cortas...")
    floyd_warshall(grafo)