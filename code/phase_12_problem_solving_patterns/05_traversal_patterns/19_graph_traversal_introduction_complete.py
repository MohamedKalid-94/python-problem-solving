"""
Graph Traversal: a graph is a dict: node -> list of neighbors (adjacency list).
BFS (queue) visits level by level. DFS (recursion/stack) goes deep first.
Always keep a `visited` set, or cycles cause infinite loops. Time O(V + E).
"""

from collections import deque


def bfs(graph, start):
    queue = deque([start])
    visited = {start}                      # mark when ADDED to the queue
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def dfs(graph, start):
    visited, order = set(), []

    def explore(node):
        if node in visited:
            return
        visited.add(node)
        order.append(node)
        for neighbor in graph[node]:
            explore(neighbor)

    explore(start)
    return order


def count_components(graph):               # groups of nodes connected to each other
    visited, components = set(), 0

    def explore(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                explore(neighbor)

    for node in graph:
        if node not in visited:
            explore(node)
            components += 1                # a new unvisited start = a new component
    return components


def has_cycle(graph):                      # undirected graph
    visited = set()

    def explore(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if explore(neighbor, node):
                    return True
            elif neighbor != parent:       # visited and not where we came from = cycle
                return True
        return False

    return any(explore(node, None) for node in graph if node not in visited)


if __name__ == "__main__":
    tree = {"A": ["B", "C"], "B": ["D"], "C": ["E"], "D": [], "E": []}
    assert bfs(tree, "A") == ["A", "B", "C", "D", "E"]
    assert dfs(tree, "A") == ["A", "B", "D", "C", "E"]
    diamond = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert bfs(diamond, "A") == ["A", "B", "C", "D"]
    assert dfs(diamond, "A") == ["A", "B", "D", "C"]
    assert count_components({1: [2], 2: [1], 3: [4], 4: [3]}) == 2
    assert count_components({}) == 0
    assert has_cycle({1: [2, 3], 2: [1, 3], 3: [1, 2]}) is True
    assert has_cycle({1: [2], 2: [1, 3], 3: [2]}) is False
    print("Graph traversal: all checks passed")