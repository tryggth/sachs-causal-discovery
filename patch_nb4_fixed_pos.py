import json, pathlib

p = pathlib.Path('04_notears_algorithm.ipynb')
nb = json.loads(p.read_text())

# Find the cell with draw_sachs_dag
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        if 'def draw_sachs_dag' in source:
            new_source = """def draw_sachs_dag(G_directed, G_undirected, title, ax, pos_map):
    G_combined = nx.DiGraph()
    G_combined.add_nodes_from(PROTEINS)
    G_combined.add_edges_from(G_directed + G_undirected)
    
    node_colors = ['#CAE1FF' if n not in ['Plcg', 'PIP2', 'PIP3'] else '#D1EEEE' for n in G_combined.nodes()]
    
    nx.draw_networkx_nodes(G_combined, pos_map, node_color=node_colors, node_size=1000, alpha=1.0, ax=ax)
    nx.draw_networkx_labels(G_combined, pos_map, font_size=9, font_weight='bold', font_color='#222', ax=ax)
    
    if G_directed:
        nx.draw_networkx_edges(G_combined, pos_map, edgelist=G_directed, edge_color='black', width=2.0,
                               arrows=True, arrowsize=20, min_source_margin=18, min_target_margin=18, ax=ax)
    if G_undirected:
        nx.draw_networkx_edges(G_combined, pos_map, edgelist=G_undirected, edge_color='gray', width=2.0,
                               arrows=False, ax=ax)
        
    ax.set_title(title, pad=15, fontsize=12, fontweight='bold')
    ax.axis('off')

# Setup Ground Truth
gt_df = pd.read_csv('GroundTruth.csv', header=None, names=['cause', 'effect'])
gt_edges = [(row['cause'], row['effect']) for _, row in gt_df.iterrows()]

# Generate a single, unified positional layout based on the Ground Truth structure
# This guarantees nodes won't move around between algorithm plots!
G_gt = nx.DiGraph()
G_gt.add_nodes_from(PROTEINS)
G_gt.add_edges_from(gt_edges)
fixed_pos = nx.spring_layout(G_gt, k=2.5, seed=42)

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Plot PC
draw_sachs_dag(pc_directed_edges, pc_undirected_edges, "1. PC Algorithm (Constraint-Based)", axes[0], fixed_pos)

# Plot NOTEARS
draw_sachs_dag(notears_edges, [], "2. NOTEARS (Continuous Optimization)", axes[1], fixed_pos)

# Plot Ground Truth
draw_sachs_dag(gt_edges, [], "3. Ground Truth Sachs DAG", axes[2], fixed_pos)

plt.tight_layout()
plt.show()"""
            # Keep as a list of lines like original representation
            cell['source'] = [line + '\n' for line in new_source.split('\n')]
            cell['source'][-1] = cell['source'][-1].rstrip('\n')

# Clear outputs
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        cell["outputs"] = []
        cell["execution_count"] = None
        
p.write_text(json.dumps(nb, indent=1))
