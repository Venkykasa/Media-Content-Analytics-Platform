import pandas as pd
import mysql.connector

df = pd.read_csv("youtube_data.csv")

df['published_at'] = pd.to_datetime(df['published_at']).dt.strftime('%Y-%m-%d %H:%M:%S')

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

print("Data loaded into MySQL successfully!")
