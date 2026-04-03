import json, pathlib

p = pathlib.Path('03_pc_algorithm.ipynb')
nb = json.loads(p.read_text())

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        for i, line in enumerate(cell['source']):
            if "gt_df = pd.read_csv('GroundTruth.csv')" in line:
                cell['source'][i] = line.replace("pd.read_csv('GroundTruth.csv')", "pd.read_csv('GroundTruth.csv', header=None, names=['cause', 'effect'])")
            if "gt_edges = [(row['Node1'], row['Node2'])" in line:
                cell['source'][i] = line.replace("row['Node1']", "row['cause']").replace("row['Node2']", "row['effect']")
                
# Clear outputs
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        cell["outputs"] = []
        cell["execution_count"] = None
        
p.write_text(json.dumps(nb, indent=1))
