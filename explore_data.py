
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/capstone_finance.csv")

print(df.shape)
print(df.head())

df.info()

print(df.isnull().sum())

print(df.describe())
