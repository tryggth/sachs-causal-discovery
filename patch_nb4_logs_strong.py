import json, pathlib

p = pathlib.Path('04_notears_algorithm.ipynb')
nb = json.loads(p.read_text())

# Add absolute logging suppression
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        for i, line in enumerate(source):
            if "logging.getLogger('castle')" in line:
                source[i] = "import os\nos.environ['CASTLE_BACKEND'] = 'pytorch'\nlogging.disable(logging.INFO)\n"
        cell['source'] = source

# Clear outputs
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        cell["outputs"] = []
        cell["execution_count"] = None
        
p.write_text(json.dumps(nb, indent=1))
