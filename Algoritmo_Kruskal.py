

class Kruskal:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [] #

   
    def add_edge(self, u, v, w):
        self.graph.append([u, v, w])

    
    def find_parent(self, parent, i):
        if parent[i] == i:
            return i
        return self.find_parent(parent, parent[i])

    
    def union_sets(self, parent, rank, x, y):
        root_x = self.find_parent(parent, x)
        root_y = self.find_parent(parent, y)

        
        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
            
            parent[root_y] = root_x
            rank[root_x] += 1

    # Algoritmo de Kruskal para encontrar el Árbol de Expansión Mínima (MST)
    def kruskal(self):
        result = []  
        i = 0  
        e = 0  

    
        self.graph = sorted(self.graph, key=lambda item: item[2])

        parent = []
        rank = []

        for node in range(self.V):
            parent.append(node)
            rank.append(0)

      
        while e < self.V - 1:
           
            if i >= len(self.graph):
                print("Error: El grafo no está conectado.")
                return

           
            u, v, w = self.graph[i]
            i = i + 1
            x = self.find_parent(parent, u)
            y = self.find_parent(parent, v)

            
            if x != y:
                e = e + 1
                result.append([u, v, w])
                self.union_sets(parent, rank, x, y)
           

      
        print("Aristas en el Árbol de Expansión Mínima (MST):")
        total_cost = 0
        for u, v, weight in result:
            total_cost += weight
            print(f"Nodo {u} -- Nodo {v}  (Peso: {weight})")
        print(f"Costo Total del MST: {total_cost}")


if __name__ == "__main__":
 
    g = Kruskal(4)
    g.add_edge(0, 1, 10)
    g.add_edge(0, 2, 6)
    g.add_edge(0, 3, 5)
    g.add_edge(1, 3, 15)
    g.add_edge(2, 3, 4)

    print("--- Ejecutando Algoritmo de Kruskal ---")
    g.kruskal()