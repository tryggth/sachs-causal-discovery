import json, pathlib

p = pathlib.Path('04_notears_algorithm.ipynb')
nb = json.loads(p.read_text())

new_text = """## 5. Evaluation:
We can see the immense power of continuous DAG optimization!

**Compare the results in the Scorecard above:**
Notice how NOTEARS outputs a full DAG directly, completely bypassing the 'Markov Equivalence' ambiguities that plagued the constraint-based PC algorithm. While relying solely on observational data without interventions still leaves certain correlations difficult to orient perfectly, formulation as a continuous optimization problem dramatically reduces false positives and provides much higher density of oriented edges.
"""

for cell in nb['cells']:
    if cell['cell_type'] == 'markdown' and '## 5. Evaluation:' in "".join(cell['source']):
        cell['source'] = [line + '\n' for line in new_text.split('\n')]
        cell['source'][-1] = cell['source'][-1].rstrip('\n')

p.write_text(json.dumps(nb, indent=1))
