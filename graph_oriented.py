class Graph():
    def __init__(self):
        self.graph = {}
    def add_edge(self, v1, v2):
        if v1 not in self.graph:
            self.graph[v1] = []
        if v2 not in self.graph:
            self.graph[v2] = []
        self.graph[v1].append(v2)
    def add_edge_list(self, edges):
        for v1, v2 in edges:
            self.add_edge(v1, v2)
    def bfs(self, start_vertex, end_vertex):
        visited = {start_vertex}
        queue = [[start_vertex]]
        while queue:
            path = queue.pop(0)
            current_vertex = path[-1]
            if current_vertex == end_vertex:
                return path
            neighbors = self.graph[current_vertex]
            for neighbor in neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    new_path = path.copy()
                    new_path.append(neighbor)
                    queue.append(new_path)
    def topological_sort(self):
        in_degree = {v: 0 for v in self.graph}
        for u in self.graph:
            for v in self.graph[u]:
                in_degree[v] = in_degree.get(v, 0) + 1

        zero_in = [v for v, d in in_degree.items() if d == 0]
        order = []
        while zero_in:
            n = zero_in.pop(0)
            order.append(n)
            for m in list(self.graph.get(n, [])):
                in_degree[m] -= 1
                if in_degree[m] == 0:
                    zero_in.append(m)

        if len(order) != len(in_degree):
            return None
        return order
    def display(self):
        for vertex in self.graph:
            print(f"{vertex} -> {self.graph[vertex]}")

if __name__ == "__main__":
    import dataarray

    print("Oriented graph using adjacency list:")
    graph = Graph()
    edges = getattr(dataarray, 'edges', None)
    if edges:
        graph.add_edge_list(edges)
    else:
        print('No edges found in dataarray; graph is empty')

    while True:
        try:
            action_value = int(input("Type in your action. 1-show the graph; 2-find shortest path between 2 vertices; 0-exit: "))
        except ValueError:
            print("Try again, your action must contain numbers only")
            continue

        if action_value == 0:
            break
        if action_value == 1:
            graph.display()
            continue
        if action_value == 2:
            vertex1 = input("Type in your start vertex: ")
            vertex2 = input("Type in your end vertex: ")
            if vertex1 not in graph.graph or vertex2 not in graph.graph:
                print("Try again, your vertex must be in the graph")
                continue
            path = graph.bfs(vertex1, vertex2)
            if path:
                print("Shortest path:", path)
            else:
                print("No path found between", vertex1, "and", vertex2)
        if action_value == 3:
            topo = graph.topological_sort()
            if topo is None:
                print('Graph is not a DAG (cycle detected) — topological order not available')
            else:
                print('Topological order:', topo)
    

