import requests
import pandas as pd
import mysql.connector

API_KEY = "AIzaSyAxDHA-O6vv12_7SgEFtAB6rd--c0g-lD8"
CHANNEL_ID = "UC_x5XG1OV2P6uZZ5FSM9Ttw"


search_url = f"https://www.googleapis.com/youtube/v3/search?key={API_KEY}&channelId={CHANNEL_ID}&part=snippet,id&order=date&maxResults=10"
response = requests.get(search_url)
data = response.json()

video_ids = []
for item in data['items']:
    if item['id']['kind'] == "youtube#video":
        video_ids.append(item['id']['videoId'])

video_string = ",".join(video_ids)
stats_url = f"https://www.googleapis.com/youtube/v3/videos?key={API_KEY}&id={video_string}&part=statistics,snippet"
stats_response = requests.get(stats_url)
stats_data = stats_response.json()

videos = []
for item in stats_data['items']:
    videos.append({
        "video_id": item['id'],
        "title": item['snippet']['title'],
        "published_at": item['snippet']['publishedAt'],
        "views": int(item['statistics'].get('viewCount', 0)),
        "likes": int(item['statistics'].get('likeCount', 0)),
        "comments": int(item['statistics'].get('commentCount', 0))
    })

# Step 3: Build DataFrame
df = pd.DataFrame(videos)

# Step 4: Add engagement rate
df['engagement_rate'] = (df['likes'] + df['comments']) / df['views']

# Step 5: Fix datetime format
df['published_at'] = pd.to_datetime(df['published_at']).dt.strftime('%Y-%m-%d %H:%M:%S')

# Step 6: Add category_id (required by dim_video schema)
df['category_id'] = 0   # use 0 instead of None

# Step 7: Create dim_video CSV
df_dim_video = df[['video_id', 'title', 'published_at', 'category_id']]
df_dim_video.to_csv("dim_video.csv", index=False)

# Step 8: Create fact_video_metrics CSV
df_fact_metrics = df[['video_id', 'views', 'likes', 'comments', 'engagement_rate']]
df_fact_metrics.to_csv("fact_video_metrics.csv", index=False)

print("CSV files created: dim_video.csv and fact_video_metrics.csv")

# Step 9: Save full CSV (optional backup)
df.to_csv("youtube_data.csv", index=False)

# Step 10: Insert into MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Prabhas@123",
    database="media_analytics"
)
cursor = conn.cursor()

for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO youtube_videos (video_id, title, published_at, views, likes, comments, engagement_rate)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            views = VALUES(views),
            likes = VALUES(likes),
            comments = VALUES(comments),
            engagement_rate = VALUES(engagement_rate)
    """, (
        row['video_id'], row['title'], row['published_at'],
        row['views'], row['likes'], row['comments'], row['engagement_rate']
    ))

conn.commit()
cursor.close()
conn.close()
print("Data inserted into MySQL successfully!")
