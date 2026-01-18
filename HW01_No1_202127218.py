# - File Name: HW01_No1_202127218.py
# - Author: Kim Sungmin
# - E-mail Address: kimsung0114@ajou.ac.kr
# - HW Number & Problem Number : Hw7_No1
# - Description: 프로그램 설명을 간단히 쓰세요
# - References: 자료구조 교재
# - Last Changed: June 12 2025
#
# Source File List for HW1_No1 :
#     - HW01_No1_202127218.py

from collections import deque

class GraphAM:
    def __init__(self, number_of_vertices, weight):
        self.n = number_of_vertices
        self.adj = weight

def read_graph_mat(infile_name):
    with open(infile_name, 'r') as f:
        n = int(f.readline().strip())
        graph = []
        for _ in range(n):
            row = list(map(int, f.readline().strip().split()))
            graph.append(row)
    return GraphAM(n, graph)

def print_graph(graph):
    print(graph.n)
    for row in graph.adj:
        print(row)

#중간중간에 작성된 코드가 잘 작동하는지 확인 할 수 있게하는 테스트 데이터를 추가한다.
test_data = [[0, 5, 11, 7], [5, 0, 2, 10000], [11, 2, 0, 10000], [7, 10000, 10000, 0]]
test_graph = GraphAM(4, test_data)

print_graph(test_graph)
print()
parent = []
set_size = 0

def init_set(nSets): #교재의 코드입니다
    global parent #교재의 코드입니다
    global set_size  #교재의 코드입니다
    set_size = nSets #교재의 코드입니다
    parent = [-1] * set_size #교재의 코드에서 for 루프를 사용한 것을 변경하였습니다

def find(id): #교재의 코드입니다
    while parent[id] >=0: #교재의 코드입니다
        id = parent[id] #교재의 코드입니다
    return id #교재의 코드입니다

def union(s1, s2): #교재의 코드입니다
    global set_size #교재의 코드입니다
    parent[s1] = s2 #교재의 코드입니다
    set_size = set_size - 1 #교재의 코드입니다

def BFS(graph, s, visited):
    queue = deque() #파이썬 내에 내장된 deque를 이훃하여 bfs를 구현한다
    visited[s] = True #시작점을 방문처리한다.
    queue.append(s)
    answer = [] #정점들을 리스트로 만든다
    while queue: # 큐에 남은 정점들이 없을 때까지 반복한다
        u = queue.popleft()
        answer.append(u)
        for v in range(graph.n):
            if graph.adj[u][v] != 0 and graph.adj[u][v] != 10000 and not visited[v]: # 서로 다른 두 정점이 연결되어있고 방문하지 않았던 경우에 방문한다
                visited[v] = True # 방문한 정점을 방문처리한다
                queue.append(v)

    print(' '.join(map(str, answer)))

#BFS 함수 구현이 잘 되었는지 확인한다
s = 0
print('BFS(출발:', s, ') : ', end="")
visited = [False]*test_graph.n
BFS(test_graph, s, visited)
print()


def MST_Kruskal(graph):
    vsize = graph.n #교재의 코드에서 인자를 받는 방식을 변경하였습니다.
    adjc = graph.adj #교재의 코드에서 인자를 받는 방식을 변경하였습니다.
    init_set(vsize) #교재의 코드입니다
    eList = [] #교재의 코드입니다
    answer = [] #교재의 코드입니다

    for i in range(vsize -1 ): #교재의 코드입니다
        for j in range(i+1, vsize): #교재의 코드입니다
            if (adjc[i][j]!= 0) and (adjc[i][j]!= 10000): #교재의 코드와 달리 이번 과제에서 주어진 데이터에선 0과 10000을 표현하여 연결되지 않음 혹은 자기자신임을 표현했기에 조건을 변경하였습니다.
                eList.append((i, j, adjc[i][j]))
    eList.sort(key = lambda x:x[2], reverse = True) #교재의 코드입니다
    edgeAccepted = 0 #교재의 코드입니다

    while edgeAccepted < vsize-1: #교재의 코드입니다
        e = eList.pop() #교재의 코드입니다
        uset = find(e[0]) #교재의 코드입니다
        vset = find(e[1]) #교재의 코드입니다
        if uset != vset: #교재의 코드입니다
            answer.append((e[0], e[1], e[2])) #교재의 코드에서 출력 형식에 맞게 변경하였습니다.
            union(uset, vset) #교재의 코드입니다
            edgeAccepted += 1 #교재의 코드입니다

    print("MST by Kruskal's Algorithm")
    for ans in answer:
        print(ans) #한 줄 씩 결과를 출력하게 합니다

MST_Kruskal(test_graph)  #코드가 잘 작성되었는지 확인합니다


def getMinVertex(dist, selected): #교재의 코드입니다
    minv = 0 #교재의 코드입니다
    min_dist = float('inf') #교재의 코드입니다
    for v in range(len(dist)): #교재의 코드입니다
        if not selected[v] and dist[v] < min_dist: #교재의 코드입니다
            min_dist = dist[v] #교재의 코드입니다
            minv = v #교재의 코드입니다
    return minv #교재의 코드입니다

def MST_Prim(graph): #교재의 코드입니다
    vsize = graph.n #교재의 코드입니다
    adjc = graph.adj #교재의 코드입니다
    dist = [float('inf')] * vsize #교재의 코드입니다
    selected = [False] * vsize #교재의 코드입니다
    dist[0] = 0 #교재의 코드입니다
    answer = [-1] * vsize #정답에 해당되는 정점의 부모와 그 가중치를 파악하기 위해 별도의 리스트를 초기화합니다

    for i in range(vsize): #교재의 코드입니다
        u = getMinVertex(dist, selected) #교재의 코드입니다
        selected[u] = True #교재의 코드입니다

        for v in range(vsize): #교재의 코드입니다
            if (adjc[u][v]!= 0) and (adjc[u][v]!= 10000): #과제에서 주어진 조건에 맞게 교재에서 나온 코드를 수정합니다
                if selected[v] == False and adjc[u][v] < dist[v]: #교재의 코드입니다
                    dist[v] = adjc[u][v] #교재의 코드입니다
                    answer[v] = u # 정답에 해당되는 정점과 그 부모 정점을 저장합니다
    print("Start from vertex (0):", end= ' ')
    for v in range(1, vsize): # 제시해주신 출력 형식에 맞게 출력하기 위해 정답에 해당되는 정점과 그 정점의 부모(한 단게 이전의 정점)와 둘 사이의 엣지가 가지는 가중치를 하나의 튜플로 묶어서 출력합니다.
        if answer[v] != -1:
            print((answer[v], v, adjc[answer[v]][v]), end=' ')
print()
MST_Prim(test_graph)
print()


def choose_vertex(dist, found): #교재의 코드입니다
    min = float('inf') #교재의 코드입니다
    minpos= -1 #교재의 코드입니다

    for i in range(len(dist)): #교재의 코드입니다
        if dist[i] < min and found[i] == False: #교재의 코드입니다
            min = dist[i] #교재의 코드입니다
            minpos = i #교재의 코드입니다
    return minpos #교재의 코드입니다

def shortest_path_dijkstra(graph, start): #교재의 코드입니다
    vsize = graph.n #교재의 코드입니다
    dist = list(graph.adj[start]) #교재의 코드입니다
    path = [start]*vsize #교재의 코드입니다
    found = [False]*vsize #교재의 코드입니다
    found[start] = True #교재의 코드입니다
    dist[start] = 0 #교재의 코드입니다

    for i in range(vsize): #교재의 코드입니다
        u = choose_vertex(dist, found) #교재의 코드입니다
        found[u] = True #교재의 코드입니다
        for w in range(vsize): #교재의 코드입니다
            if dist[u] + graph.adj[u][w] < dist[w]: #교재의 코드입니다
                dist[w] = dist[u] + graph.adj[u][w] #교재의 코드입니다
                path[w] = u #교재의 코드입니다

    print("Shortest Path Dijkstar")
    for i in range(vsize):
        if i == start:
            continue
        way = [] #경로를 기록할 리스트를 생성한다
        current = i # 현재의 정점의 번호를 담을 변수 current를 생성한다
        while current != start:
            way.append(current) # 현재의 정점을 way에 추가한다
            current = path[current] # current의 값을 갱신한다
        way.append(start) #마지막으로 시작점을 way 리스트에 추가한다
        way_str = " <- ".join(map(str, way)) #way 안에 추가된 순서대로 중간에 " <- "를 추가하여 새로운 스트링으로 만든다
        print(f"[최단경로: {start}->{i} (거리: {dist[i]})] {way_str}") # 형식에 맞게 출력한다.
print()
start = 0
shortest_path_dijkstra(test_graph, start)


def shortest_path_floyd(graph): #교재의 코드입니다
    vsize = graph.n #교재의 코드입니다
    A = list(graph.adj) #교재의 코드입니다

    for i in range(vsize): #교재의 코드입니다
        A[i] =list(graph.adj[i]) #교재의 코드입니다
    for k in range(vsize): #교재의 코드입니다
        for i in range(vsize): #교재의 코드입니다
            for j in range(vsize): #교재의 코드입니다
                if A[i][k] + A[k][j] < A[i][j]: #교재의 코드입니다
                    A[i][j] = A[i][k] + A[k][j] #교재의 코드입니다
    print("Shortest Path By Floyd's Algorithm")
    print('========================================')
    for i in range(vsize): #교재의 코드입니다
        for j in range(vsize): #교재의 코드입니다
            print("%4d"%A[i][j], end=' ') #교재의 코드입니다
        print()
print()
shortest_path_floyd(test_graph)