import numpy as np
import pandas as pd
deltheta = np.pi * 0.05
p = 40
angleless1 = np.arange(-deltheta, p * deltheta, deltheta)
angle = np.append(angleless1[1:], (p * deltheta))
angleplus1 = np.append(angle[1:], ((p+1) * deltheta))
df = pd.DataFrame({"sin":np.sin(angleless1)})
df["cosine"] = np.cos(angle)
df["sine"] = np.sin(angle)
df["sinee"] = np.sin(angleplus1)
df["diff"] = (df["sinee"] - df["sin"]) / (2 * deltheta)
df["theta"] = angle
df = df.drop(columns='sin')
df = df.drop(columns='sinee')
def dfr():
    return df