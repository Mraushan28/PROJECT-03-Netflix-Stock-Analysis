

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime

data = pd.read_csv("NFLX.csv")
print(data)

# Data cleaning 
clean = data.isnull().sum()
print(clean)

# check data type
data_type=data.dtypes
print(data_type)

# covert date (object) to datetime

data["Date"] = pd.to_datetime(data["Date"])

"""

# 1. Objective -> Volume of stock Traded...

sns.set(rc={"figure.figsize":(10,5)})

sns.lineplot(x=data["Date"],y=data["Volume"],label="Volume")
plt.title('Volume of stock versus time')
# plt.show()

"""

"""
# Object-> Netflix Stock Price -High,open,close

data.plot(x="Date",y=['High','Close','Open'],title="Netflix stock price")
# plt.show()

"""


# Object-> Netflix Stock Price -Day,Month ,Year Wise...

# Extract Day, Month, and Year
data["Day"] = data["Date"].dt.day
data["Month"] = data["Date"].dt.month
data["Year"] = data["Date"].dt.year


fig,axes = plt.subplots(3,1,figsize=(15,10))

#days graph

axes[0].plot(data["Day"], data["Volume"],color="blue",linewidth=2)
axes[0].set_xlabel("Day")
axes[0].set_ylabel("Volume")
axes[0].set_title("Netflix Stock Price - Day Wise")
axes[0].grid(True)

# Months Graph...

month_avg = data.groupby("Month")["Volume"].mean().reset_index()
axes[1].plot(month_avg["Month"], month_avg["Volume"], color='orange', marker='o', linewidth=2)
axes[1].set_title("Netflix Stock Price - Month Wise (Average)", fontsize=13, fontweight="bold")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Avg Close Price (USD)")
axes[1].grid(True)

# Year Graph..

year_avg = data.groupby("Year")["Close"].mean().reset_index()
axes[2].plot(year_avg["Year"], year_avg["Close"], color='green', marker='o', linewidth=2)
axes[2].set_title(" Netflix Stock Price - Year Wise (Average)", fontsize=13, fontweight="bold")
axes[2].set_xlabel("Year")
axes[2].set_ylabel("Avg Close Price (USD)")
axes[2].grid(True)




plt.tight_layout()
plt.show()

