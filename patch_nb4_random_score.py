import json, pathlib

p = pathlib.Path('04_notears_algorithm.ipynb')
nb = json.loads(p.read_text())

replacement_str = """import random

# Generate a Random Guess DAG for a baseline comparison
# (For every pair: 33% no edge, 33% A->B, 33% B->A)
random.seed(42)
random_edges = []
proteins_len = len(PROTEINS)
for i in range(proteins_len):
    for j in range(i + 1, proteins_len):
        choice = random.choice(['none', 'forward', 'backward'])
        if choice == 'forward':
            random_edges.append((PROTEINS[i], PROTEINS[j]))
        elif choice == 'backward':
            random_edges.append((PROTEINS[j], PROTEINS[i]))

scores = {
    "Random Guess (Baseline)": score_dag(random_edges, [], gt_edges),
    "PC Algorithm": score_dag(pc_directed_edges, pc_undirected_edges, gt_edges),
    "NOTEARS": score_dag(notears_edges, [], gt_edges)
}"""

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        if 'scores = {' in source and '"PC Algorithm":' in source:
            source = source.replace("""scores = {
    "PC Algorithm": score_dag(pc_directed_edges, pc_undirected_edges, gt_edges),
    "NOTEARS": score_dag(notears_edges, [], gt_edges)
}""", replacement_str)
            cell['source'] = [line + '\n' for line in source.split('\n')]
            cell['source'][-1] = cell['source'][-1].rstrip('\n')

# Clear outputs
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        cell["outputs"] = []
        cell["execution_count"] = None

p.write_text(json.dumps(nb, indent=1))
