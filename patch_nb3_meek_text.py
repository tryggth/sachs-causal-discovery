import json, pathlib

p = pathlib.Path('03_pc_algorithm.ipynb')
nb = json.loads(p.read_text())

# Loop through all markdown cells and apply replacements
for cell in nb['cells']:
    if cell['cell_type'] == 'markdown':
        source = cell['source']
        for i, line in enumerate(source):
            if "2. **Meek Rules:**" in line:
                source[i] = "2. **Meek Rules:** After all definitive colliders are found, apply logical rules to orient remaining edges. These rules exist to avoid creating *new* colliders or impossible cycles. For example:\n"
                
                # Insert the examples as new lines right after
                # We do this safely by putting it all in one string or inserting elements
                if len(source) == i + 1 or "*Rule 1" not in source[i+1]:
                    source.insert(i+1, "    *   *Rule 1 (No new colliders):* If $A \\rightarrow B - C$ exists (where A and C are not adjacent), it is compelled to $A \\rightarrow B \\rightarrow C$. If it were $B \\leftarrow C$, we would have discovered it as a collider in Phase 1!\n")
                    source.insert(i+2, "    *   *Rule 2 (No cycles):* If we have a directed path $A \\rightarrow B \\rightarrow C$ and an undirected edge $A - C$, we orient it as $A \\rightarrow C$ to prevent a causal time-travel loop.")
                    
            # Fix latex meta characters rendering loosely
            if "orientates as a collider:" in line and "Mek" in line:
                source[i] = line.replace("`Mek \\rightarrow Akt \\leftarrow Erk`", "$Mek \\rightarrow Akt \\leftarrow Erk$")
        cell['source'] = source

# Clear outputs
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        cell["outputs"] = []
        cell["execution_count"] = None
        
p.write_text(json.dumps(nb, indent=1))
