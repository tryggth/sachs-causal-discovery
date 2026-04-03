import pandas as pd
import numpy as np
from causallearn.utils.cit import CIT
from pathlib import Path
from itertools import combinations

real_conditions = ['cd3cd28', 'cd3cd28_icam2', 'cd3cd28_aktinhib', 'cd3cd28_g0076', 'cd3cd28_psitect', 'cd3cd28_u0126', 'cd3cd28_ly', 'pma', 'b2camp']
dfs = []
for c in real_conditions:
    dfs.append(pd.read_csv(f'Data Files/{c}.csv'))
df = pd.concat(dfs, ignore_index=True)
PROTEINS = ['Raf', 'Mek', 'Erk', 'Akt', 'PKA', 'PKC', 'Plcg', 'PIP2', 'PIP3', 'P38', 'Jnk']
data = np.log10(df[PROTEINS].to_numpy() + 1)
cit = CIT(data, 'fisherz')

idxs = [0, 1, 2, 3] # Raf, Mek, Erk, Akt
names = ['Raf', 'Mek', 'Erk', 'Akt']
print("Size 0")
for i, j in combinations(idxs, 2):
    p = cit(i, j, [])
    print(f"{PROTEINS[i]}-{PROTEINS[j]} | [] = {p:.2e}")

print("\nSize 1")
for i, j in combinations(idxs, 2):
    for k in idxs:
        if k != i and k != j:
            p = cit(i, j, [k])
            print(f"{PROTEINS[i]}-{PROTEINS[j]} | [{PROTEINS[k]}] = {p:.2e}")
            
print("\nSize 2")
for i, j in combinations(idxs, 2):
    others = [x for x in idxs if x != i and x != j]
    p = cit(i, j, others)
    print(f"{PROTEINS[i]}-{PROTEINS[j]} | {PROTEINS[others[0]]},{PROTEINS[others[1]]} = {p:.2e}")

