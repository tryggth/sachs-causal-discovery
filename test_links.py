import json
from pathlib import Path
for p in sorted(Path('.').glob('*.ipynb')):
   nb = json.loads(p.read_text())
   for cell in reversed(nb['cells']):
       if cell['cell_type'] == 'markdown':
           print(f'\\n--- {p.name} ---')
           print(''.join(cell['source']))
           break
