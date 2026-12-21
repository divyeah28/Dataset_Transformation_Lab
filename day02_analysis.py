import pandas as pd
import numpy as np
df=pd.read_csv("day02_usage.csv")
chat=df["Chat"].to_numpy()
video=df["Video"].to_numpy()
study=df["Study"].to_numpy()
games=df["Games"].to_numpy()
print(len(chat))
print(chat.sum())
print(video.sum())
print(study.sum())
print(games.sum())
#part B:
print(round(chat.mean(),1))
print(round(video.mean(),1))
print(round(study.mean(),1))
print(round(games.mean(),1))
#part C:
study_minus_games=study-games
print(study_minus_games)
print("study best value:",study_minus_games.argmax()+1)
print("study worst value:",study_minus_games.argmin()+1)
#part D:
app_names=["Chat","Video","Study","Games"]
daily_total=chat+video+study+games
for i in range(30):
    values=[chat[i],video[i],study[i],games[i]]
    max_pos=np.argmax(values)
    print("Day",i+1,"winner:",app_names[max_pos])
chat_share=chat/daily_total*100
video_share=video/daily_total*100
study_share=study/daily_total*100
games_share=games/daily_total*100
print("Chat share:",np.round(chat_share,1))
print("Video share:",np.round(video_share,1))
print("Study share:",np.round(study_share,1))
print("Games share:",np.round(games_share,1))

#part E:
apps=df[["Chat","Video","Study","Games"]].to_numpy()
print(apps.shape)

print(apps.sum(axis=0))
print(apps.sum(axis=1))
print(apps.mean(axis=0))
print(apps.mean(axis=1))
print(apps.max(axis=0))
print(apps.max(axis=1))
print(apps.min(axis=0))
print(apps.min(axis=1))

print(apps.argmax(axis=1))
app_names=np.array(["Chat","Video","Study","Games"])
print(np.unique(app_names[apps.argmax(axis=1)],return_counts=True))

daily_total=apps.sum(axis=1)
print(daily_total.shape)
daily_total_col=daily_total.reshape(30,1)
print(daily_total_col)

daily_share=apps/daily_total_col
daily_share_percent=daily_share*100
print(daily_share_percent[0])
print(daily_share_percent[0].sum())
app_max=apps.max()
norm=apps/app_max
print(np.round(norm,2))
print(norm.shape)

#part E:
days=df["Day"].to_numpy()
weekend_mask=(days%7==6)|(days%7==0)
print(weekend_mask)
print([~weekend_mask])

#weekend avg
weekend_apps=apps[weekend_mask]
weekend_avg=weekend_apps.mean(axis=0)
print(np.round(weekend_avg,2))
weekday_apps=apps[~weekend_mask]
weekday_avg=weekday_apps.mean(axis=0)
print("Weekend avg: ",np.round(weekend_avg,2))
print("Weekday avg: ",np.round(weekday_avg,2))

busiest_day=daily_total.argmax()
print(busiest_day+1)
print(daily_total[busiest_day])

