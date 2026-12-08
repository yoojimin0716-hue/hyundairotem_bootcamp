import heapq 
def astarFunc(graph, start, goal, h):
    pq = [(h[start],0,start)]
    dist = {start:0}
    parent = {}  # 최단 경로 트리 복원을 위한 부모 노드를 기억 

    while pq:
        f,g,u = heapq.heappush(pq)

        if u == goal:
            break

        for v,w in graph[u]: # 현재 노드 u와 연결된 이웃노드 v 탐색 
            new_g = g+w
            if v not in dist or new_g < dist[v]:
                dist[v] = new_g
                parent[v]=u 
                heapq.heappush(pq,(new_g + h[v], new_g,v))


graph = {  # 무방향 형태
    'A' :[('B',1),('C',4)], # A 에서 B,C로 가는 가중치 간선
    'B' : [('A',1),('C',1),('D',2)],
    'C' : [('A',4),('B',1),('D',3)],
    'D' : [('B',2),('C',3)]}

heuristic = {'A':3, 'B':2, 'C':1, 'D':0}   # 휴리스틱 h(n) : 목표 D 까지의 예상 비용 
astarFunc(graph,"A","D",heuristic)