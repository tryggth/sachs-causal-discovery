import json, pathlib

p = pathlib.Path('04_notears_algorithm.ipynb')
nb = json.loads(p.read_text())

scorecard_code = """# 4. Objective Scorecard
def score_dag(directed, undirected, gt):
    gt_set = set(gt)
    gt_undirected_set = {tuple(sorted(e)) for e in gt}
    
    gen_directed = set(directed)
    gen_undirected = set(undirected)
    gen_all_undirected = {tuple(sorted(e)) for e in directed + undirected}
    
    correct_dir = len(gen_directed.intersection(gt_set))
    reversed_dir = len([(u,v) for (u,v) in gen_directed if (v,u) in gt_set])
    undirected_correct_link = len([e for e in gen_undirected if tuple(sorted(e)) in gt_undirected_set])
    
    missing = len([e for e in gt_set if tuple(sorted(e)) not in gen_all_undirected])
    false_positives = len(gen_all_undirected - gt_undirected_set)
    
    return {
        "Correct Edges (Directed)": correct_dir,
        "Reversed Edges": reversed_dir,
        "Undirected (Missing Orientation)": undirected_correct_link,
        "Missing Edges (From GT)": missing,
        "False Positives": false_positives
    }

scores = {
    "PC Algorithm": score_dag(pc_directed_edges, pc_undirected_edges, gt_edges),
    "NOTEARS": score_dag(notears_edges, [], gt_edges)
}

score_df = pd.DataFrame(scores)
display(score_df)
"""

# Find the index of the final evaluation markdown cell
target_idx = None
for i, cell in enumerate(nb['cells']):
    if cell['cell_type'] == 'markdown' and "## 4. Evaluation:" in "".join(cell['source']):
        target_idx = i
        # Update the header number to 5 to make room for Scorecard!
        cell['source'][0] = cell['source'][0].replace("## 4. Evaluation", "## 5. Evaluation")
        
if target_idx is not None:
    # Insert the new code cell right before the evaluation markdown
    new_cell = {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + '\n' for line in scorecard_code.split('\n')]
    }
    new_cell['source'][-1] = new_cell['source'][-1].rstrip('\n')
    nb['cells'].insert(target_idx, new_cell)

# Clear all outputs so we can cleanly execute
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        cell["outputs"] = []
        cell["execution_count"] = None

p.write_text(json.dumps(nb, indent=1))
