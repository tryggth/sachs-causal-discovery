import pandas as pd
import numpy as np
from causallearn.utils.cit import CIT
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

cit = CIT(data, 'fisherz')
# Mek:1, Erk:2, Akt:3
print(f"Mek_Akt (size=0):     {cit(1, 3, [])}")
print(f"Akt_Erk (size=0):      {cit(3, 2, [])}")
print(f"Mek_Erk (size=0):      {cit(1, 2, [])}")
print(f"Mek_Akt|Erk (size=1): {cit(1, 3, [2])}")
print(f"Akt_Erk|Mek (size=1): {cit(3, 2, [1])}")
print(f"Mek_Erk|Akt (size=1): {cit(1, 2, [3])}")
