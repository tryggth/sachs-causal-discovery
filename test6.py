import pandas as pd
import numpy as np
from causallearn.utils.cit import CIT
from pathlib import Path
from itertools import combinations

# Pool data
real_conditions = ['cd3cd28', 'cd3cd28_icam2', 'cd3cd28_aktinhib', 'cd3cd28_g0076', 'cd3cd28_psitect', 'cd3cd28_u0126', 'cd3cd28_ly', 'pma', 'b2camp']
dfs = []
for c in real_conditions:
    dfs.append(pd.read_csv(f'Data Files/{c}.csv'))
df = pd.concat(dfs, ignore_index=True)
PROTEINS = ['Raf', 'Mek', 'Erk', 'Akt', 'PKA', 'PKC', 'Plcg', 'PIP2', 'PIP3', 'P38', 'Jnk']
df = df[PROTEINS]
data = np.log10(df.to_numpy() + 1)
cit = CIT(data, 'fisherz')

# Find what separates Raf(0) from Akt(3)!
adj_Raf = [1, 4, 9, 7, 8, 2] # Some random neighbors.
# Let's just try all nodes
nodes = list(range(11))
nodes.remove(0)
nodes.remove(3)
for n1 in nodes:
    for n2 in nodes:
        if n1 < n2:
            p = cit(0, 3, [n1, n2])
            if p > 0.01:
                print(f"Raf_Akt | {PROTEINS[n1]}, {PROTEINS[n2]} = {p}")

