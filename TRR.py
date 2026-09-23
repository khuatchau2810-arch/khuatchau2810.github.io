# ==========================================================
# CHƯƠNG TRÌNH THUẬT TOÁN ĐỒ THỊ
# Euler - Hamilton - Kruskal - Prim - Dijkstra
# ==========================================================


# ==========================================================
# 1. EULER
# Tìm chu trình Euler trong đồ thị vô hướng
# Điều kiện:
# - Đồ thị liên thông
# - Mọi đỉnh có bậc chẵn
# ==========================================================

def euler(graph):

    # Kiểm tra bậc các đỉnh
    for v in graph:
        if len(graph[v]) % 2 != 0:
            print("Khong co chu trinh Euler!")
            return

    # Sao chép đồ thị
    g = {v: graph[v].copy() for v in graph}

    # Chọn đỉnh bắt đầu
    start = next(iter(g))

    stack = [start]
    circuit = []

    # Thuật toán Hierholzer
    while stack:

        v = stack[-1]

        if len(g[v]) > 0:

            u = g[v].pop()

            g[u].remove(v)

            stack.append(u)

        else:

            circuit.append(stack.pop())

    circuit.reverse()

    # Kiểm tra đã đi qua tất cả các cạnh chưa
    so_canh = sum(len(graph[v]) for v in graph) // 2

    if len(circuit) != so_canh + 1:
        print("Khong co chu trinh Euler!")
        return

    print("\nCHU TRINH EULER:")
    print(" -> ".join(circuit))


# ==========================================================
# 2. HAMILTON
# Tìm chu trình Hamilton
# Chu trình Hamilton đi qua mỗi đỉnh đúng một lần
# và quay lại đỉnh ban đầu.
# ==========================================================

def hamilton(graph):

    vertices = list(graph.keys())

    if len(vertices) == 0:
        print("Do thi rong!")
        return

    start = vertices[0]

    path = [start]

    visited = {start}

    def backtrack(current):

        # Đã đi qua tất cả các đỉnh
        if len(path) == len(vertices):

            # Phải có cạnh quay lại đỉnh đầu
            return start in graph[current]

        # Thử các đỉnh chưa đi qua
        for next_vertex in graph[current]:

            if next_vertex not in visited:

                visited.add(next_vertex)
                path.append(next_vertex)

                if backtrack(next_vertex):
                    return True

                # Quay lui
                path.pop()
                visited.remove(next_vertex)

        return False

    if backtrack(start):

        path.append(start)

        print("\nCHU TRINH HAMILTON:")
        print(" -> ".join(path))

    else:

        print("\nKHONG CO CHU TRINH HAMILTON!")


# ==========================================================
# 3. KRUSKAL
# Tìm cây khung nhỏ nhất (MST)
# ==========================================================

def kruskal(vertices, edges):

    # Sắp xếp các cạnh theo trọng số tăng dần
    edges = sorted(edges, key=lambda x: x[2])

    parent = {}

    # Mỗi đỉnh ban đầu là một tập riêng
    for v in vertices:
        parent[v] = v

    def find(v):

        if parent[v] != v:
            parent[v] = find(parent[v])

        return parent[v]

    def union(u, v):

        root_u = find(u)
        root_v = find(v)

        if root_u == root_v:
            return False

        parent[root_v] = root_u

        return True

    mst = []
    total = 0

    # Duyệt các cạnh từ nhỏ đến lớn
    for u, v, weight in edges:

        # Chỉ lấy cạnh nếu không tạo chu trình
        if union(u, v):

            mst.append((u, v, weight))
            total += weight

            # Cây khung có n - 1 cạnh
            if len(mst) == len(vertices) - 1:
                break

    # Kiểm tra đồ thị liên thông
    if len(mst) != len(vertices) - 1:

        print("\nKhong ton tai cay khung!")
        print("Do thi khong lien thong.")
        return

    print("\nCAY KHUNG NHO NHAT - KRUSKAL:")

    for u, v, weight in mst:
        print(f"{u} -- {v} : {weight}")

    print("Tong trong so =", total)


# ==========================================================
# 4. PRIM
# Tìm cây khung nhỏ nhất
# ==========================================================

def prim(graph, start):

    if start not in graph:
        print("Dinh bat dau khong ton tai!")
        return

    visited = {start}

    mst = []

    total = 0

    while len(visited) < len(graph):

        min_edge = None

        # Tìm cạnh nhỏ nhất nối:
        # đỉnh đã chọn -> đỉnh chưa chọn
        for u in visited:

            for v, weight in graph[u]:

                if v not in visited:

                    if min_edge is None or weight < min_edge[2]:

                        min_edge = (u, v, weight)

        # Không tìm được cạnh
        if min_edge is None:

            print("\nKhong ton tai cay khung!")
            print("Do thi khong lien thong.")
            return

        u, v, weight = min_edge

        mst.append((u, v, weight))

        total += weight

        visited.add(v)

    print("\nCAY KHUNG NHO NHAT - PRIM:")

    for u, v, weight in mst:
        print(f"{u} -- {v} : {weight}")

    print("Tong trong so =", total)


# ==========================================================
# 5. DIJKSTRA
# Tìm đường đi ngắn nhất từ một đỉnh đến các đỉnh khác
#
# Điều kiện:
# Trọng số cạnh phải >= 0
# ==========================================================

def dijkstra(graph, start):

    if start not in graph:
        print("Dinh bat dau khong ton tai!")
        return

    # Kiểm tra trọng số không âm
    for u in graph:

        for v, weight in graph[u]:

            if weight < 0:

                print("Dijkstra khong dung duoc voi canh co trong so am!")
                return

    # Khoảng cách ban đầu
    distance = {}

    # Đỉnh trước đó
    previous = {}

    for v in graph:

        distance[v] = float("inf")
        previous[v] = None

    distance[start] = 0

    visited = set()

    while len(visited) < len(graph):

        current = None

        # Tìm đỉnh chưa xét có khoảng cách nhỏ nhất
        for v in graph:

            if v not in visited:

                if current is None:
                    current = v

                elif distance[v] < distance[current]:
                    current = v

        # Không còn đỉnh có thể đi tới
        if current is None or distance[current] == float("inf"):
            break

        visited.add(current)

        # Cập nhật khoảng cách
        for neighbor, weight in graph[current]:

            new_distance = distance[current] + weight

            if new_distance < distance[neighbor]:

                distance[neighbor] = new_distance

                previous[neighbor] = current

    print("\nDUONG DI NGAN NHAT TU", start)

    for target in graph:

        if distance[target] == float("inf"):

            print(f"{start} -> {target}: Khong co duong di")

        else:

            path = []

            current = target

            # Truy ngược đường đi
            while current is not None:

                path.append(current)

                current = previous[current]

            path.reverse()

            print(
                f"{start} -> {target}: "
                f"{' -> '.join(path)} "
                f"(do dai = {distance[target]})"
            )


# ==========================================================
# DỮ LIỆU ĐỒ THỊ KHÔNG TRỌNG SỐ
# Dùng cho Euler và Hamilton
# ==========================================================

graph = {

    "A": ["B", "C"],

    "B": ["A", "C", "D"],

    "C": ["A", "B", "D"],

    "D": ["B", "C"]
}


# ==========================================================
# DỮ LIỆU CẠNH CÓ TRỌNG SỐ
# Dùng cho Kruskal
# ==========================================================

vertices = ["A", "B", "C", "D"]

edges = [

    ("A", "B", 1),

    ("A", "C", 4),

    ("B", "C", 2),

    ("B", "D", 5),

    ("C", "D", 3)
]


# ==========================================================
# ĐỒ THỊ CÓ TRỌNG SỐ
# Dùng cho Prim và Dijkstra
# ==========================================================

weighted_graph = {

    "A": [
        ("B", 1),
        ("C", 4)
    ],

    "B": [
        ("A", 1),
        ("C", 2),
        ("D", 5)
    ],

    "C": [
        ("A", 4),
        ("B", 2),
        ("D", 3)
    ],

    "D": [
        ("B", 5),
        ("C", 3)
    ]
}


# ==========================================================
# MENU
# ==========================================================

while True:

    print("\n========================================")
    print("       CHUONG TRINH THUAT TOAN DO THI")
    print("========================================")

    print("1. Euler")
    print("2. Hamilton")
    print("3. Kruskal")
    print("4. Prim")
    print("5. Dijkstra")
    print("0. Thoat")

    print("========================================")

    choice = input("Nhap lua chon: ")

    if choice == "1":

        euler(graph)

    elif choice == "2":

        hamilton(graph)

    elif choice == "3":

        kruskal(vertices, edges)

    elif choice == "4":

        prim(weighted_graph, "A")

    elif choice == "5":

        dijkstra(weighted_graph, "A")

    elif choice == "0":

        print("Da thoat chuong trinh!")
        break

    else:

        print("Lua chon khong hop le!")