import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

nodes=pd.read_csv("C:\\Users\\PC\\Downloads\\mlb_teams.csv",encoding="utf-16"
)
edges=pd.read_csv("C:\\Users\\PC\\Downloads\\mlb_games.csv",encoding="utf-16"
)

# 3) Yönsüz ağ oluştur (tekrarlayan kenarları sil)
G = nx.Graph()

# Kenar ekleme
for i, row in edges.iterrows():
    x = row["away_team"]
    y = row["home_team"]
    if x != y:
        G.add_edge(x, y)

# 4) AĞI ÇİZDİR
plt.figure(figsize=(10, 7))
nx.draw(G, node_size=50, with_labels=False)
plt.title("UNDIRECTED NETWORK (G)")
plt.show()

# 5) YÖNLÜ AĞ OLUŞTUR VE ÇİZDİR
G_directed=nx.DiGraph()
for i, row in edges.iterrows():
    G_directed.add_edge(row["away_team"], row["home_team"])


plt.figure(figsize=(10, 7))
nx.draw(G_directed, node_size=50, with_labels=False)
plt.title("DIRECTED NETWORK (G_directed)")
plt.show()

# 6) DERECELER
degrees = dict(G.degree())
print("Degrees:", degrees)

# 7) ORTALAMA DERECE
avg_degree = sum(degrees.values()) / len(degrees)
print("Average Degree:", avg_degree)

# 8) DERECE HİSTOGRAMI
plt.hist(list(degrees.values()))
plt.title("Degree Histogram")
plt.show()

# 9–14) MERKEZİYET METRİKLERİ
deg_cent = nx.degree_centrality(G)
close_cent = nx.closeness_centrality(G)
between_cent = nx.betweenness_centrality(G)
eigen_cent = nx.eigenvector_centrality(G)
katz_cent = nx.katz_centrality(G)
pagerank = nx.pagerank(G)

# 15) MODULARITY 
import networkx.algorithms.community as community
comms = community.greedy_modularity_communities(G)
mod = community.modularity(G, comms)
print("Modularity:", mod)

# 16) DENSITY
dens = nx.density(G)
print("Density:", dens)

# 17) AVERAGE CLUSTERING
avg_cluster = nx.average_clustering(G)
print("Average Clustering:", avg_cluster)

# 18) DIAMETER (sadece bağlı bileşende hesaplanır)
if nx.is_connected(G):
    print("Diameter:", nx.diameter(G))
else:
    print("Diameter hesaplanamadı.")


# 19) DERECE DAĞILIMI
deg = list(dict(G.degree()).values())
plt.hist(deg)
plt.title("Degree Distribution")
plt.xlabel("Degree")
plt.ylabel("Frequency")
plt.show()

