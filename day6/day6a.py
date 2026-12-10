file = open("input.txt","r")

node_map={}


for line in file:
    [node, edges]=line.strip().split("-")
    edge_list=edges.split(",")

    node_map.setdefault(node, set()).update(edge_list)
    for edge in edge_list:
        node_map.setdefault(edge, set()).add(node)

graph = {node: set(neighbors) for node, neighbors in node_map.items()}
    
k = 1
    
while len(graph) > 1:
    to_remove = [node for node, neighbors in graph.items() if len(neighbors) <= k]
        
    if not to_remove:
        k += 1
        continue
            
    for node in to_remove:
        if len(graph) <= 1:
            break
                
        for neighbor in list(graph[node]):
            graph[neighbor].discard(node)
                
        del graph[node]
print(node_map)
print(list(graph.keys())[0])


