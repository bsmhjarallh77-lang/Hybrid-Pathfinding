import heapq


# دالة التخمين (Heuristic) باستخدام مسافة مانهاتن والوزن
def heuristic(a, b, w):
    return w * (abs(a[0] - b[0]) + abs(a[1] - b[1]))


def astar_search(start, goal, grid, weight, rows, cols):
    # قائمة العقد المفتوحة (Priority Queue)
    open_list = []
    # العناصر: (التكلفة الكلية f, النقطة الحالية, تكلفة المسار g, المسار المقطوع)
    heapq.heappush(open_list, (0, tuple(start), 0, [tuple(start)]))
    visited = set()
    nodes_expanded = 0

    while open_list:
        f, current, g, path = heapq.heappop(open_list)
        nodes_expanded += 1

        if current == tuple(goal):
            return path, nodes_expanded

        if current in visited: continue
        visited.add(current)

        # التحرك في الاتجاهات الأربعة
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = current[0] + dx, current[1] + dy

            # التأكد من أن النقطة داخل الحدود وليست جداراً
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                new_g = g + 1
                new_f = new_g + heuristic((nx, ny), goal, weight)
                heapq.heappush(open_list, (new_f, (nx, ny), new_g, path + [(nx, ny)]))

    return None, nodes_expanded