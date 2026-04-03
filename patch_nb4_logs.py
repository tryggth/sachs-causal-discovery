import json, pathlib

p = pathlib.Path('04_notears_algorithm.ipynb')
nb = json.loads(p.read_text())

# Add logging suppression to the first code cell where we import warnings
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        for i, line in enumerate(source):
            if "warnings.filterwarnings('ignore')" in line:
                source.insert(i+1, "import logging\n")
                source.insert(i+2, "logging.getLogger('castle').setLevel(logging.ERROR)\n")
                break
        cell['source'] = source

# Clear outputs
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        cell["outputs"] = []
        cell["execution_count"] = None
        
p.write_text(json.dumps(nb, indent=1))
