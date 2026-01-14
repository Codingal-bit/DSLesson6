import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb

df = pd.read_csv("Data Science\Lesson 6\penguins_size.csv")
print(df)
sb.heatmap([df["culmen_length_mm"], df["culmen_depth_mm"], df["flipper_length_mm"], df["body_mass_g"]])
plt.show()
sb.histplot(df["sex"])
plt.show()
sb.countplot(data=df, x='island', palette="RdPu")
plt.show()
sb.pairplot(df)
plt.show()