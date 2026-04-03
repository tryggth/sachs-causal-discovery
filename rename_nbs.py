import os
import json
from pathlib import Path

# 1. Rename files using git mv
os.system("git mv 05_correlation_flow_in_dags.ipynb temp.ipynb")
os.system("git mv 04_notears_algorithm.ipynb 05_notears_algorithm.ipynb")
os.system("git mv 03_pc_algorithm.ipynb 04_pc_algorithm.ipynb")
os.system("git mv temp.ipynb 03_correlation_flow_in_dags.ipynb")

def update_nb(filename, replacements):
    p = Path(filename)
    nb = json.loads(p.read_text())
    for cell in nb['cells']:
        if cell['cell_type'] == 'markdown':
            for i, line in enumerate(cell['source']):
                for old_text, new_text in replacements.items():
                    if old_text in line:
                        line = line.replace(old_text, new_text)
                cell['source'][i] = line
    p.write_text(json.dumps(nb, indent=1))

# Update 03_correlation_flow_in_dags.ipynb (formerly 05)
update_nb('03_correlation_flow_in_dags.ipynb', {
    '# Notebook 05': '# Notebook 03',
    'Notebook 06': 'Notebook 04'
})

# Update 04_pc_algorithm.ipynb (formerly 03)
update_nb('04_pc_algorithm.ipynb', {
    '# Notebook 03': '# Notebook 04'
})

# Update 05_notears_algorithm.ipynb (formerly 04)
update_nb('05_notears_algorithm.ipynb', {
    '# Notebook 04': '# Notebook 05',
    'Notebook 03': 'Notebook 04'
})
