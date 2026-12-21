import pandas as pd
df=pd.read_csv("day02_usage.csv")
import matplotlib.pyplot as plt
fig,axes=plt.subplots(2,1,figsize=(12,8))
days=df["Day"].to_numpy()
app_names=["Chat","Video","Study","Games"]
apps=df[["Chat","Video","Study","Games"]].to_numpy()
for i in range(len(app_names)):
    plt.plot(days,apps[:,i])
ax1 = axes[0]
#enumerate
for i in range(len(app_names)):
    ax1.plot(
        days,
        apps[:, i],
        marker="o",
        markersize=4,
        label=app_names[i]
    )

ax1.set_title("Daily App Usage During the Month")
ax1.set_xlabel("Day")
ax1.set_ylabel("Usage (minutes)")
ax1.legend(ncol=4)
ax1.grid(True, alpha=0.3)

# Annotate the busiest day
target_y = apps[busiest_position].max()

ax1.annotate(
    f"Busiest day: Day {busiest_day}",
    xy=(busiest_day, target_y),
    xytext=(25, 25),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->")
)

plt.show()