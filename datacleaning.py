import pandas as pd
train = pd.read_csv('/home/elcrush07/Downloads/house-prices-advanced-regression-techniques/train.csv')
#   MENGHITUNG MISSING VALUE
missing_values = train.isnull().sum()
missing_values[missing_values > 0]
#   MEMISAHKAN DATA YANG MISSING VALUE < 1000 DAN >= 1000
less = missing_values[missing_values < 1000].index
over = missing_values[missing_values >= 1000].index
#   MENGISI MISSING VALUE DENGAN MEDIAN(data numeri
numeric_features = train[less].select_dtypes(include=['number']).columns
train[numeric_features] = train[numeric_features].fillna(train[numeric_features].median())
#   MENGISI MISSING VALUE    DENGAN MODUS(data kategorikal)
kategorical_features = train[less].select_dtypes(include=['object']).columns
for column in kategorical_features:
    train[column] = train[column].fillna(train[column].mode()[0])
#   MENGHAPUS DATA YANG MISSING VALUE >= 1000
df = train.drop(columns=over)
#   CEK
missing_values = df.isnull().sum()
missing_values[missing_values > 0]

