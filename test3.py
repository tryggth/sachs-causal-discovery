import pandas as pd
import numpy as np
from causallearn.search.ConstraintBased.PC import pc
from pathlib import Path

# Pool data
DATA_DIR = Path('Data Files')
real_conditions = ['cd3cd28', 'cd3cd28_icam2', 'cd3cd28_aktinhib', 'cd3cd28_g0076', 'cd3cd28_psitect', 'cd3cd28_u0126', 'cd3cd28_ly', 'pma', 'b2camp']
dfs = []
for c in real_conditions:
    dfs.append(pd.read_csv(f'Data Files/{c}.csv'))
df = pd.concat(dfs, ignore_index=True)
PROTEINS = ['Raf', 'Mek', 'Erk', 'Akt', 'PKA', 'PKC', 'Plcg', 'PIP2', 'PIP3', 'P38', 'Jnk']
df = df[PROTEINS]
data = np.log10(df.to_numpy() + 1)

cg = pc(data, 0.01, 'fisherz', node_names=PROTEINS)
print(cg.G)
