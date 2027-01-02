import pandas as pd

df = pd.read_csv("customers.csv")

# data = [10,20,30,40]
# df = pd.Series(data)
# print(df["creditLimit"].dtype)
# print(df.shape)
# print(df.ndim)
# print(df.ndim)
# print(df.size)
# print(df.columns)


# aggregate functions  / statistical function
# mean()
# mode()
# median()
# max()
# min()
# sum()
# std()
# print(df["creditLimit"].mode())


# selcting columns

# single select    == print(df["columnname"])
# multiple select  == print(df[["customerName","customerNumber"]])


# loc
# iloc

# print(df.loc[0:2,["customerNumber","customerName"]])
# print(df.iloc[2,6])

# conditional filtering
# 
# single condition

# res = df[df["creditLimit"] > 50000]
# print(res[["customerName","creditLimit"]])

# / multiple condition

# res = df[(df["creditLimit"] > 50000) & (df["country"] == "USA")]
# print(res[["customerName","creditLimit","country"]])

# sorting

# res = df.sort_values(by="creditLimit",ascending=True)
# print(res)


# Group_by

# res = df.groupby("country")["creditLimit"].mean()
# print(res)

# res = df.groupby("country")["creditLimit"].sum()
# print(res)

# missing values

# print(df.isna())

# res = df["salesRepEmployeeNumber"].fillna(0)
# print(res)

# print(res.to_excel("task.xlsx"))


# dropna()

# res = df.dropna()
# print(res)

# print(res.to_excel("task1.xlsx"))

# data cleaning
# res = df["customerNumber"].drop_duplicates()
# print(res)

# res = df.rename(columns={"customerNumber":"Cust_Num"})
# print(res.columns)

# print(df.dtypes)


res = df["creditLimit"].astype(int)
print(res.dtypes)
