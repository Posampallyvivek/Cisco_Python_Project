import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt



df = pd.read_csv("received_data.csv")

sns.set(style="whitegrid")
# add title to main figure

top_countries = df.nlargest(10, "population")
top_countries_area = df.nlargest(10, "area")

fig, axes = plt.subplots(1, 3, figsize=(21, 7))
# add main title to the figure all three figures on top
fig.suptitle("Countries by Population and Area Survey Report Dashboard", fontsize=16)
sns.scatterplot(data=df, x="population", y="area", ax=axes[0])
axes[0].set_xlabel("Population")
axes[0].set_ylabel("Area (sq km)")
axes[0].set_title("Population vs Area")

sns.barplot(data=top_countries, x="name", y="population", ax=axes[1])
axes[1].set_xlabel("Country")
axes[1].set_ylabel("Population")
axes[1].set_title("Top 10 Countries by Population")

sns.barplot(data=top_countries_area, x="name", y="area", ax=axes[2])
axes[2].set_xlabel("Country")
axes[2].set_ylabel("Area (sq km)")
axes[2].set_title("Top 10 Countries by Area")

for ax in axes[1:]:
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")

plt.tight_layout()
plt.show()
