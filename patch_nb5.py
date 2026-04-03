import json, pathlib

p = pathlib.Path('05_correlation_flow_in_dags.ipynb')
nb = json.loads(p.read_text())

for cell in nb['cells']:
    if cell['cell_type'] == 'markdown':
        for i, line in enumerate(cell['source']):
            if '**Adjacent Nodes**' in line:
                cell['source'][i] = line.replace('0.795', '0.799')
            if '**Distant Nodes**' in line:
                cell['source'][i] = line.replace('0.380', '0.520')
            if '(-0.81' in line or '($-0.81$' in line:
                cell['source'][i] = line.replace('-0.81', '-0.90')

p.write_text(json.dumps(nb, indent=1))
