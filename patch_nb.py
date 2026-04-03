import json, pathlib

p = pathlib.Path('02_causal_graphs_d_separation.ipynb')
nb = json.loads(p.read_text())

# 1. Fix user warnings
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        for i, line in enumerate(cell['source']):
            if "nx.draw_networkx_edges(G, pos, edgelist=undirected_edges" in line:
                cell['source'][i] = line.replace(", min_source_margin=16, min_target_margin=16", "")

# 2. Fix motif drawings:
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source_code = "".join(cell['source'])
        if "Chain (A" in source_code:
            for i, line in enumerate(cell['source']):
                if "1. Chain" in line or "draw_motif(axes[0]" in line:
                    cell['source'][i] = line.replace("'B', 'C'", "'B', 'D'").replace("'C': (1, 0.5)", "'D': (1, 0.5)").replace("Chain (A → B → C)", "Chain (A → B → D)")
                if "2. Fork" in line or "draw_motif(axes[1]" in line:
                    cell['source'][i] = line.replace("'B', 'A'", "'A', 'B'").replace("'B', 'C'", "'A', 'C'").replace("'A': (0, 0), 'B': (0.5, 1), 'C': (1, 0)", "'B': (0, 0), 'A': (0.5, 1), 'C': (1, 0)").replace("Fork (A ← B → C)", "Fork (B ← A → C)")
                if "3. Collider" in line or "draw_motif(axes[2]" in line:
                    cell['source'][i] = line.replace("'A', 'B'", "'B', 'D'").replace("'C', 'B'", "'C', 'D'").replace("'A': (0, 1), 'B': (0.5, 0)", "'B': (0, 1), 'D': (0.5, 0)").replace("Collider (A → B ← C)", "Collider (B → D ← C)")
        if "Chain: A → B → C" in source_code:
            for i, line in enumerate(cell['source']):
                if "draw_motif(axes[0]" in line:
                    cell['source'][i] = line.replace("'B', 'C'", "'B', 'D'").replace("'C': (1, 0.5)", "'D': (1, 0.5)").replace("Chain: A → B → C", "Chain: A → B → D")
                if "draw_motif(axes[1]" in line:
                    cell['source'][i] = line.replace("'B', 'C'", "'B', 'D'").replace("'C': (1, 0.5)", "'D': (1, 0.5)").replace("Fork: A ← B → C", "Fork: A ← B → D")
                if "draw_motif(axes[2]" in line:
                    cell['source'][i] = line.replace("'C', 'B'", "'D', 'B'").replace("'C': (1, 0.5)", "'D': (1, 0.5)").replace("Chain: A ← B ← C", "Chain: A ← B ← D")

# 3. Markdown text replacements
replacements = {
    "**A → B → C**": "**A → B → D**",
    "A causes B, which in turn causes C.": "A causes B, which in turn causes D.",
    "A and C are dependent (correlated). Changes in A flow through B to affect C.": "A and D are dependent (correlated). Changes in A flow through B to affect D.",
    "knowing A tells us nothing new about C if we already know B": "knowing A tells us nothing new about D if we already know B",
    "$A \perp\!\!\!\perp C \mid B$": "$A \perp\!\!\!\perp D \mid B$",
    
    "**A ← B → C**": "**B ← A → C**",
    "B causes both A and C.": "A causes both B and C.",
    "A and C are dependent. If B is high, both A and C will be high.": "B and C are dependent. If A is high, both B and C will be high.",
    "If we condition on B, the association between A and C disappears. They only moved together because B was moving them both.": "If we condition on A, the association between B and C disappears. They only moved together because A was moving them both.",
    "$A \\perp\\!\\!\\!\\perp C \\mid B$": "$B \perp\!\!\!\perp C \mid A$",
    
    "**A → B ← C**": "**B → D ← C**",
    "A and C both cause B.": "B and C both cause D.",
    "A and C are **independent**. The fact that my car won't start (B) doesn't mean my battery being dead (A) is correlated with me being out of gas (C) generally.": "B and C are **independent**. The fact that my car won't start (D) doesn't mean my battery being dead (B) is correlated with me being out of gas (C) generally.",
    "If we condition on B, A and C become **dependent**. If I observe my car won't start (B), and I see the battery is fine (~A), it becomes highly likely that I am out of gas (C).": "If we condition on D, B and C become **dependent**. If I observe my car won't start (D), and I see the battery is fine (~B), it becomes highly likely that I am out of gas (C).",
    "$A \\not\\perp\\!\\!\\!\\perp C \\mid B$": "$B \\not\\perp\!\!\!\perp C \mid D$",
    
    "Chain** ($A \\rightarrow B \\rightarrow C$)": "Chain** ($A \\rightarrow B \\rightarrow D$)",
    "Fork** ($A \\leftarrow B \\rightarrow C$)": "Fork** ($A \\leftarrow B \\rightarrow D$)",
    "A \\not\\perp\\!\\!\\!\\perp C$": "A \\not\\perp\\!\\!\\!\\perp D$",
    "A \\perp\\!\\!\\!\\perp C \\mid B$": "A \\perp\\!\\!\\!\\perp D \\mid B$",
    "A - B - C": "A - B - D"
}

for cell in nb['cells']:
    if cell['cell_type'] == 'markdown':
        for i, line in enumerate(cell['source']):
            for old, new in replacements.items():
                line = line.replace(old, new)
                
            # Specifically handle the A \not\perp\!\!\!\perp case with backslashes
            line = line.replace("$A \\not\\perp\\!\\!\\!\\perp C$", "$A \\not\\perp\\!\\!\\!\\perp D$")
            line = line.replace("$A \\perp\\!\\!\\!\\perp C \\mid B$", "$A \\perp\\!\\!\\!\\perp D \\mid B$")
            cell['source'][i] = line
            
# Clear outputs
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        cell["outputs"] = []
        cell["execution_count"] = None
        
p.write_text(json.dumps(nb, indent=1))
print("Patched successfully!")
