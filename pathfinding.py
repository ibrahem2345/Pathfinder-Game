import heapq
import pygame


def get_neighbors(node, width, height, GRID_SIZE):
    neighbors = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)]:
        x2, y2 = node[0] + dx, node[1] + dy
        if 0 <= x2 < width // GRID_SIZE and 0 <= y2 < height // GRID_SIZE:
            neighbors.append((x2, y2))
    return neighbors


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def a_star(start, goal, width, height, GRID_SIZE, obstacles):
    open_list = []
    heapq.heappush(open_list, (0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}
    open_set = {start}

    def is_walkable(node):
        node_rect = pygame.Rect(node[0] * GRID_SIZE, node[1] * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        return not any(obstacle.colliderect(node_rect) for obstacle in obstacles)

    def reconstruct_path(came_from, current):
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path

    while open_list:
        current = heapq.heappop(open_list)[1]
        open_set.remove(current)

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(current, width, height, GRID_SIZE):
            if not is_walkable(neighbor):
                continue
            tentative_g_score = g_score[current] + 1
            if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = g_score[neighbor] + heuristic(neighbor, goal)
                if neighbor not in open_set:
                    open_set.add(neighbor)
                    heapq.heappush(open_list, (f_score[neighbor], neighbor))

    return []


# Example usage
if __name__ == "__main__":
    start = (0, 0)
    goal = (5, 5)
    width, height, GRID_SIZE = 600, 400, 20
    obstacles = [pygame.Rect(3 * GRID_SIZE, 2 * GRID_SIZE, GRID_SIZE, GRID_SIZE)]

    path = a_star(start, goal, width, height, GRID_SIZE, obstacles)
    print("Path:", path)
