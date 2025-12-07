from collections import deque, defaultdict

class EdmondsKarp:
    def __init__(self, nodes):
        # Ініціалізація списку суміжності та словника пропускних здатностей
        self.nodes = nodes
        self.adj = {u: [] for u in nodes}
        self.cap = defaultdict(lambda: 0)

    def add_edge(self, u, v, c):
        # Додаємо пряме ребро
        if v not in self.adj[u]:
            self.adj[u].append(v)
        # Додаємо зворотне ребро
        if u not in self.adj[v]:
            self.adj[v].append(u)
        # Якщо є кілька ребер між вершинами – додаємо пропускну здатність
        self.cap[(u, v)] += c
        # Ініціалізуємо зворотну пропускну здатність як 0
        _ = self.cap[(v, u)]

    def bfs(self, s, t, parent):
        # Пошук у ширину для знаходження шляху з ненульовою пропускною здатністю
        for n in parent:
            parent[n] = None
        parent[s] = s
        q = deque([s])
        while q:
            u = q.popleft()
            for v in self.adj[u]:
                if parent[v] is None and self.cap[(u, v)] > 0:
                    parent[v] = u
                    if v == t:
                        return True
                    q.append(v)
        return False

    def max_flow(self, s, t):
        # Основний цикл алгоритму Едмондса-Карпа
        parent = {n: None for n in self.nodes}
        flow = 0
        while self.bfs(s, t, parent):
            # Знаходимо мінімальну пропускну здатність (bottleneck) на шляху
            bottleneck = float('inf')
            v = t
            while v != s:
                u = parent[v]
                bottleneck = min(bottleneck, self.cap[(u, v)])
                v = u
            # Збільшуємо потік та оновлюємо залишкові пропускні здатності
            v = t
            while v != s:
                u = parent[v]
                self.cap[(u, v)] -= bottleneck
                self.cap[(v, u)] += bottleneck
                v = u
            flow += bottleneck
        return flow

# Побудова графа
S = "SOURCE"
T = "SINK"

terminals = ["Термінал 1", "Термінал 2"]
warehouses = ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]
stores = [f"Магазин {i}" for i in range(1, 15)]

nodes = [S, T] + terminals + warehouses + stores
ek = EdmondsKarp(nodes)

# Джерело → термінали (пропускна здатність дорівнює сумі вихідних ребер терміналу)
ek.add_edge(S, "Термінал 1", 25 + 20 + 15)  # 60
ek.add_edge(S, "Термінал 2", 15 + 30 + 10)  # 55

# Термінали → склади
ek.add_edge("Термінал 1", "Склад 1", 25)
ek.add_edge("Термінал 1", "Склад 2", 20)
ek.add_edge("Термінал 1", "Склад 3", 15)

ek.add_edge("Термінал 2", "Склад 3", 15)
ek.add_edge("Термінал 2", "Склад 4", 30)
ek.add_edge("Термінал 2", "Склад 2", 10)

# Склади → магазини
ek.add_edge("Склад 1", "Магазин 1", 15)
ek.add_edge("Склад 1", "Магазин 2", 10)
ek.add_edge("Склад 1", "Магазин 3", 20)

ek.add_edge("Склад 2", "Магазин 4", 15)
ek.add_edge("Склад 2", "Магазин 5", 10)
ek.add_edge("Склад 2", "Магазин 6", 25)

ek.add_edge("Склад 3", "Магазин 7", 20)
ek.add_edge("Склад 3", "Магазин 8", 15)
ek.add_edge("Склад 3", "Магазин 9", 10)

ek.add_edge("Склад 4", "Магазин 10", 20)
ek.add_edge("Склад 4", "Магазин 11", 10)
ek.add_edge("Склад 4", "Магазин 12", 15)
ek.add_edge("Склад 4", "Магазин 13", 5)
ek.add_edge("Склад 4", "Магазин 14", 10)

# Магазини → кінцева вершина споживання (споживання необмежене, тому ставимо дуже велике значення)
INF = 10**9
for st in stores:
    ek.add_edge(st, T, INF)


if __name__ == "__main__":
    # Обчислення максимального потоку
    maxflow = ek.max_flow(S, T)
    print("Максимальний потік:", maxflow)

    # Вивід фактичних потоків
    def get_flow(u, v):
        return ek.cap[(v, u)]

    for term in terminals:
        for wh in warehouses:
            if get_flow(term, wh) > 0:
                print(f"{term} → {wh}: {get_flow(term, wh)}")
        for st in stores:
            if get_flow(term, st) > 0:
                print(f"{term} → {st}: {get_flow(term, st)}")
