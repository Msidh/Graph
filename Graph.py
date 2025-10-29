graph = {
    "A":["B", "D", "C"],
    "B":["A","E"],
    "C":["A","D"],
    "D":["A","C"],
    "E":["B"]
}

def bfs(graph, source):
    visited = set()
    queue = [source]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            print(node)
            visited.add(node)
            for i in graph[node]:
                queue.append(i)


print(bfs(graph,"A"))

def bfsd(graph, source):
     visited = set()
     queue = [source]
     distance = {
         source:0
     }
     while queue:
         node = queue.pop(0)
         if node not in visited:
            print(node + str(distance))
            visited.add(node)
            for i in graph[node]:
               queue.append(i)
               distance[i] = distance[node] + 1

print(bfsd(graph,"A"))