class Vertex:
    def __init__(self, name, neighbors):
        self.name = name
        self.neighbors = neighbors


def breadth_first_search(graph, start):
    print("Обход в ширину (BFS):")

    visited = []
    queue = []
    queue.append(start)
    while len(queue) > 0:
        current = queue[0]
        queue.pop(0)
        if current not in visited:
            print(current, end=" ")
            visited.append(current)
            if current in graph:
                for neighbor in graph[current]:
                    if neighbor not in visited:
                        queue.append(neighbor)
    print()

def depth_first_search(graph, start):
    print("Обход в глубину (DFS):")

    visited = []
    stack = []
    stack.append(start)
    while len(stack) > 0:
        current = stack.pop()
        if current not in visited:
            print(current, end=" ")
            visited.append(current)
            if current in graph:
                for neighbor in graph[current]:
                    if neighbor not in visited:
                        stack.append(neighbor)

    print()


if __name__ == "__main__":
    graph = {
        "A": ["B", "C", "D"],
        "B": ["A", "E", "F"],
        "C": ["A", "G", "H"],
        "D": ["A", "I"],
        "E": ["B", "J"],
        "F": ["B", "K"],
        "G": ["C"],
        "H": ["C", "L"],
        "I": ["D", "M"],
        "J": ["E"],
        "K": ["F", "N"],
        "L": ["H"],
        "M": ["I"],
        "N": ["K"]
    }

    print("\nСтруктура графа:")
    for vertex in graph:
        print(f"{vertex} -> {graph[vertex]}")

    start = "A"

    print(f"\n\nНачинаем обход с вершины: {start}")

    breadth_first_search(graph, start)

    depth_first_search(graph, start)

