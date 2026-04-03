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
# Raf:0, Mek:1, Akt:3
print(f"Raf_Mek (size=0):     {cit(0, 1, [])}")
print(f"Mek_Akt (size=0):     {cit(1, 3, [])}")
print(f"Raf_Akt (size=0):     {cit(0, 3, [])}")
print(f"Raf_Mek|Akt (size=1): {cit(0, 1, [3])}")
print(f"Mek_Akt|Raf (size=1): {cit(1, 3, [0])}")
print(f"Raf_Akt|Mek (size=1): {cit(0, 3, [1])}")
