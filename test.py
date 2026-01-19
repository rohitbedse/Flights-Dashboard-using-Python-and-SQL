import pandas as pd
from ydata_profiling import ProfileReport

df = pd.read_csv("Dataset/swiggy.csv")

profile = ProfileReport(df, explorative=True)
profile.to_file("report.html")
