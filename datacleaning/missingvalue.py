import pandas as pd
train = pd.read_csv('/home/elcrush07/Downloads/house-prices-advanced-regression-techniques/train.csv')
missing_values = train.isnull().sum()
missing_values[missing_values > 0]
print(missing_values[missing_values > 0])