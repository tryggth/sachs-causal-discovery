import pandas as pd
import numpy as np
from causallearn.utils.cit import CIT

df = pd.read_csv('Data Files/cd3cd28.csv')
cols = ['Raf', 'Mek', 'Erk']
data = np.log10(df[cols].to_numpy() + 1)

cit = CIT(data, 'fisherz')
# 0:Raf, 1:Mek, 2:Erk
print(f"Raf_Mek (size=0): {cit(0, 1, [])}")
print(f"Mek_Erk (size=0): {cit(1, 2, [])}")
print(f"Raf_Erk (size=0): {cit(0, 2, [])}")
print(f"Raf_Mek|Erk (size=1): {cit(0, 1, [2])}")
print(f"Mek_Erk|Raf (size=1): {cit(1, 2, [0])}")
print(f"Raf_Erk|Mek (size=1): {cit(0, 2, [1])}")
