import pandas as pd
import numpy as np
from castle.algorithms import Notears

# Load full pooled data instead of just one
real_conditions = ['cd3cd28', 'cd3cd28_icam2', 'cd3cd28_aktinhib', 'cd3cd28_g0076', 'cd3cd28_psitect', 'cd3cd28_u0126', 'cd3cd28_ly', 'pma', 'b2camp']
dfs = [pd.read_csv(f'Data Files/{c}.csv') for c in real_conditions]
df = pd.concat(dfs, ignore_index=True)
PROTEINS = ['Raf', 'Mek', 'Erk', 'Akt', 'PKA', 'PKC', 'Plcg', 'PIP2', 'PIP3', 'P38', 'Jnk']
data_log = np.log10(df[PROTEINS].to_numpy() + 1)

# Standardize data
data_std = (data_log - data_log.mean(axis=0)) / data_log.std(axis=0)

nt = Notears(w_threshold=0.0)
nt.learn(data_std)
w = nt.weight_causal_matrix
print("Max weight:", np.abs(w).max())
print("Mean weight:", np.abs(w).mean())
print(w.round(3))
