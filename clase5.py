import json
import networkx as nx
import matplotlib.pyplot as plt

# Cargar el JSON (puede ser desde un archivo o directamente como string)
data_json = '''
{
  "persons": [
    {"name": "Javi", "colleague": ["Gustavo", "Pablo"]},
    {"name": "Gustavo", "colleague": ["Javi", "Pablo"]},
    {"name": "Pablo", "colleague": ["Javi", "Gustavo"]},
    {"name": "Roberto", "colleague": ["Pablo"]}
  ]
}
'''

# Parsear el JSON
data = json.loads(data_json)

# Crear el grafo
G = nx.Graph()

# Agregar nodos y aristas 
for persona in data["persons"]:
    nombre = persona["name"]
    G.add_node(nombre)
    for amigo in persona["colleague"]:
        G.add_edge(nombre, amigo)

# Dibujar el grafo
plt.figure(figsize=(8, 6))
nx.draw(G, with_labels=True, node_color='lightgreen', edge_color='gray', node_size=2000, font_size=12)
plt.title("Colleague Synergy Network Graph")
plt.show()
