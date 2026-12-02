---
title: Graph Theory in Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/02_MATHEMATICAL_FOUNDATIONS/16_GRAPH_THEORY.md
document_type: document
last_reviewed: 2026-11-30
---
# Graph Theory in Quantitative Finance

## Definition

Graph theory studies mathematical structures used to model pairwise relations between objects. In finance, graphs model financial networks, contagion, systemic risk, and complex interdependencies in markets.

## Core Concepts

### Graph Definitions

**Graph**: G = (V, E) where V is set of vertices (nodes) and E is set of edges.

**Directed Graph**: Edges have direction (ordered pairs).

**Weighted Graph**: Edges have weights (numerical values).

**Complete Graph**: Every pair of vertices connected by edge.

**Bipartite Graph**: Vertices can be partitioned into two sets with edges only between sets.

**Financial Application**: 
- Financial networks (banks, institutions)
- Contagion pathways
- Market structure

### Graph Representations

**Adjacency Matrix**: A where Aᵢⱼ = 1 if edge (i,j) exists, 0 otherwise.

**Adjacency List**: For each vertex, list of adjacent vertices.

**Incidence Matrix**: M where Mᵢⱼ = 1 if vertex i incident to edge j.

**Financial Application**: 
- Network analysis
- Algorithm selection
- Data storage

### Graph Properties

**Degree**: Number of edges incident to vertex.

**In-Degree/Out-Degree**: For directed graphs.

**Path**: Sequence of vertices where consecutive vertices connected by edges.

**Cycle**: Path that starts and ends at same vertex.

**Connected**: Path exists between any two vertices.

**Component**: Maximal connected subgraph.

**Financial Application**: 
- Centrality measures
- Connectivity analysis
- Systemic importance

### Trees

**Tree**: Connected acyclic graph.

**Spanning Tree**: Tree containing all vertices of graph.

**Minimum Spanning Tree**: Spanning tree with minimum total edge weight.

**Financial Application**: 
- Optimal network structures
- Minimum cost connections
- Efficient pathways

### Graph Algorithms

**Breadth-First Search (BFS)**: Explore vertices level by level.

**Depth-First Search (DFS)**: Explore as far as possible along each branch.

**Dijkstra's Algorithm**: Find shortest paths from source to all vertices.

**Prim's Algorithm**: Find minimum spanning tree.

**Kruskal's Algorithm**: Find minimum spanning tree.

**Financial Application**: 
- Network analysis
- Shortest path in financial networks
- Optimal routing

## Applications in Quantitative Finance

### 1. Financial Networks

**Banking Network**: Vertices = banks, edges = exposures/relationships.

**Interbank Lending**: Weighted edges represent loan amounts.

**Financial Application**: 
- Systemic risk analysis
- Contagion modeling
- Stress testing

### 2. Centrality Measures

**Degree Centrality**: Number of connections.

**Betweenness Centrality**: Number of shortest paths passing through vertex.

**Closeness Centrality**: Average distance to all other vertices.

**Eigenvector Centrality**: Based on eigenvector of adjacency matrix.

**Financial Application**: 
- Systemically important institutions
- Key market participants
- Risk concentration

### 3. Contagion and Systemic Risk

**Default Cascade**: One default triggers others through network.

**Threshold Models**: Vertex defaults if losses exceed threshold.

**Financial Application**: 
- Systemic risk measurement
- Stress testing
- Capital allocation

### 4. Market Structure

**Order Book Graph**: Vertices = orders, edges = relationships.

**Market Microstructure**: Trading as network problem.

**Financial Application**: 
- Market design
- Liquidity analysis
- Trading strategies

### 5. Portfolio Networks

**Correlation Network**: Edges represent significant correlations.

**Minimum Spanning Tree**: Extract most important connections.

**Financial Application**: 
- Portfolio construction
- Diversification
- Factor analysis

### 6. Blockchain and DeFi

**Transaction Graph**: Vertices = addresses, edges = transactions.

**Smart Contract Graph**: Contracts as vertices, calls as edges.

**Financial Application**: 
- Cryptocurrency analysis
- DeFi protocol structure
- On-chain analytics

## Advanced Topics

### Network Science

**Small-World Networks**: High clustering, short path lengths.

**Scale-Free Networks**: Power-law degree distribution.

**Random Graphs**: Erdős-Rényi model.

**Financial Application**: 
- Financial network topology
- Resilience analysis
- Network formation

### Community Detection

**Modularity**: Measure of community structure.

**Algorithms**: Girvan-Newman, Louvain, spectral clustering.

**Financial Application**: 
- Market segmentation
- Institution clusters
- Risk groups

### Dynamic Networks

**Temporal Networks**: Networks that change over time.

**Cascading Failures**: Time-dependent contagion.

**Financial Application**: 
- Time-varying exposures
- Dynamic systemic risk
- Crisis evolution

## Common Pitfalls

1. **Network construction**: Choice of edges and weights affects results
2. **Data quality**: Incomplete or noisy network data
3. **Interpretation**: Centrality doesn't always mean importance
4. **Static vs dynamic**: Many financial networks are dynamic
5. **Causality**: Correlation in network doesn't imply causation

## Key References

- *Networks* - Mark Newman
- *Graph Theory* - Reinhard Diestel
- *Network Science* - Albert-László Barabási
- *Financial Networks* - Allen and Babus

## Exercises

1. Construct financial network from exposure data
2. Compute centrality measures for banking network
3. Apply Dijkstra's algorithm to find shortest path
4. Detect communities in correlation network
5. Model contagion in banking network
