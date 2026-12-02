import pandas as pd
import plotly as pl
import matplotlib.pyplot as mp
import plotly.graph_objects as go

df = pd.read_csv("adult.csv")
df.info()
df.columns = ["age","workclass","fnlwgt","education","educationnum","marriedstatus","occupation","relationship","race","gender","capitalgain","capitalloss","hoursperweek","nativecountry","income"]
df.info()


print(df.head(10))

print(df.shape)

print(df.dtypes)

print(df.isnull().sum())

print(df["income"].value_counts())

print((df["income"]==" >50K").sum())

print(df["age"].mean())

print(df["hoursperweek"].max())
print(df["hoursperweek"].min())

print(df["workclass"].value_counts())

print((df["age"] > 40).sum())

print(df[["gender","age"]].groupby("gender").mean())

print(df[["hoursperweek","occupation"]].groupby("occupation").mean())

print(df.groupby("education")["age"].count())

print(df.groupby("occupation").size().nlargest(1))
