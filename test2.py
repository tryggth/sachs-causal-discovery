import pandas as pd
import numpy as np
from causallearn.utils.cit import CIT
from pathlib import Path

# Pool data
DATA_DIR = Path('Data Files')
real_conditions = ['cd3cd28', 'cd3cd28_icam2', 'cd3cd28_aktinhib', 'cd3cd28_g0076', 'cd3cd28_psitect', 'cd3cd28_u0126', 'cd3cd28_ly', 'pma', 'b2camp']
dfs = []
for c in real_conditions:
    dfs.append(pd.read_csv(f'Data Files/{c}.csv')[['Plcg', 'PIP2', 'PKC']])
df = pd.concat(dfs, ignore_index=True)
data = np.log10(df.to_numpy() + 1)

cit = CIT(data, 'fisherz')
# 0:Plcg, 1:PIP2, 2:PKC
print(f"Plcg_PIP2 (size=0):     {cit(0, 1, [])}")
print(f"PIP2_PKC (size=0):      {cit(1, 2, [])}")
print(f"Plcg_PKC (size=0):      {cit(0, 2, [])}")
print(f"Plcg_PIP2|PKC (size=1): {cit(0, 1, [2])}")
print(f"PIP2_PKC|Plcg (size=1): {cit(1, 2, [0])}")
print(f"Plcg_PKC|PIP2 (size=1): {cit(0, 2, [1])}")
