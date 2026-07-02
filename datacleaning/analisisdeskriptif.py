import pandas as pd
train = pd.read_csv('/home/elcrush07/Downloads/house-prices-advanced-regression-techniques/train.csv')
print(train.describe(include='all'))