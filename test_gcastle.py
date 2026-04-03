import pandas as pd
import numpy as np
from castle.algorithms import Notears

# Load a bit of data
df = pd.read_csv('Data Files/cd3cd28.csv')
PROTEINS = ['Raf', 'Mek', 'Erk', 'Akt', 'PKA', 'PKC', 'Plcg', 'PIP2', 'PIP3', 'P38', 'Jnk']
data = np.log10(df[PROTEINS].to_numpy() + 1)

# Run Notears
nt = Notears(w_threshold=0.3)
nt.learn(data)
print(nt.causal_matrix)
