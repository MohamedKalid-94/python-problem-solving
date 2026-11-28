"""
Queue Pattern: first in, first out (FIFO). Use collections.deque (popleft is O(1)).
list.pop(0) is O(n), so do not use a list as a big queue.
"""

from collections import deque


def process_tasks(tasks):
    queue = deque(tasks)
    done = []
    while queue:
        done.append(queue.popleft())       # oldest task first
    return done


def bfs_order(graph, start):
    queue = deque([start])
    seen = {start}                         # mark when ADDED, so nothing is queued twice
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return order


def shortest_path_length(graph, start, goal):     # BFS = fewest steps (no weights)
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        node, steps = queue.popleft()
        if node == goal:
            return steps
        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, steps + 1))
    return -1


if __name__ == "__main__":
    assert process_tasks(["Email", "Report", "Meeting"]) == ["Email", "Report", "Meeting"]
    tree = {"A": ["B", "C"], "B": ["D"], "C": ["E"], "D": [], "E": []}
    assert bfs_order(tree, "A") == ["A", "B", "C", "D", "E"]
    diamond = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert bfs_order(diamond, "A") == ["A", "B", "C", "D"]          # D only once
    cycle = {"A": ["B"], "B": ["A"]}
    assert bfs_order(cycle, "A") == ["A", "B"]                      # no infinite loop
    assert shortest_path_length(diamond, "A", "D") == 2
    assert shortest_path_length(tree, "D", "A") == -1
    print("Queue pattern: all checks passed")