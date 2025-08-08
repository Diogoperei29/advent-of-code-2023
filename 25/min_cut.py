# Python program for finding min-cut in the given graph 
# Complexity : (E*(V^3)) 
# Total augmenting path = VE and BFS 
# with adj matrix takes :V^2 times 

from collections import defaultdict 

# This class represents a directed graph
# using adjacency matrix representation 
class Graph: 

	def __init__(self,graph): 
		self.graph = graph # residual graph 
		self.org_graph = [i[:] for i in graph] 
		self. ROW = len(graph) 
		self.COL = len(graph[0]) 


	'''Returns true if there is a path from 
	source 's' to sink 't' in 
	residual graph. Also fills 
	parent[] to store the path '''
	def BFS(self, s, t, parent): 

		visited =[False]*(self.ROW) 
		queue=[] 
		queue.append(s) 
		visited[s] = True
		while queue: 
			u = queue.pop(0)  
			for ind, val in enumerate(self.graph[u]): 
				if visited[ind] == False and val > 0 : 
					queue.append(ind) 
					visited[ind] = True
					parent[ind] = u 

		return True if visited[t] else False
		
	def dfs(self, graph,s,visited):
		visited[s]=True
		for i in range(len(graph)):
			if graph[s][i]>0 and not visited[i]:
				self.dfs(graph,i,visited)

	# Returns the min-cut of the given graph 
	def minCut(self, source, sink): 

		# This array is filled by BFS and to store path 
		parent = [-1]*(self.ROW) 

		max_flow = 0 # There is no flow initially 
		while self.BFS(source, sink, parent) : 

			# Find minimum residual capacity of the edges along the 
			# path filled by BFS. Or we can say find the maximum flow 
			# through the path found. 
			path_flow = float("Inf") 
			s = sink 
			while(s != source): 
				path_flow = min (path_flow, self.graph[parent[s]][s]) 
				s = parent[s] 

			# Add path flow to overall flow 
			max_flow += path_flow 

			# update residual capacities of the edges and reverse edges 
			# along the path 
			v = sink 
			while(v != source): 
				u = parent[v] 
				self.graph[u][v] -= path_flow 
				self.graph[v][u] += path_flow 
				v = parent[v] 

		visited=len(self.graph)*[False]
		self.dfs(self.graph,s,visited)

		# print the edges which initially had weights 
		# but now have 0 weight 
		for i in range(self.ROW): 
			for j in range(self.COL): 
				if self.graph[i][j] == 0 and\
				self.org_graph[i][j] > 0 and visited[i]: 
					print (str(i) + " - " + str(j) )


# Create a graph given in the above diagram 
graph = [[0, 1, 1, 0, 0, 0], 
		[1, 0, 1, 1, 0, 0], 
		[1, 1, 0, 1, 1, 0], 
		[0, 1, 1, 0, 1, 1], 
		[0, 0, 1, 1, 0, 1], 
		[0, 0, 0, 1, 1, 0]] 

g = Graph(graph) 

source = 1; sink = 5

g.minCut(source, sink) 

# This code is contributed by Neelam Yadav 
