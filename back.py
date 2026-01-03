from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import numpy as np 
import emoji




def fetch_stats(selected_user, data):

    extractor = URLExtract()

    
    if selected_user != 'Users':
        data = data[data['user'] == selected_user]

    num_messages = len(data)
    num_words = 0
    media = 0
    links = 0
    for msg in data['message']:
        if not isinstance(msg, str):
            continue

       
        num_words += len(msg.split())

       
        if msg == '<Media omitted>':
            media += 1

       
        if 'http' in msg:  
            links += len(extractor.find_urls(msg))

    return num_messages, num_words, media, links


def most_busy_users(data):
  bar=  data['user'].value_counts().head()
  pie= round((data['user'].value_counts()/data.shape[0])*100,2).reset_index()
  return bar,pie


def create_wordcloud(user, data):

   
    if user != 'Users':
        data = data[data['user'] == user]

  
    data = data[
        (data['user'] != 'Notification') &
        (data['message'] != '<Media omitted>')
    ]
    with open("stopwords.txt", "r") as f:
        stop = set(f.read().split())

    words = []

    for msg in data['message']:
        if isinstance(msg, str):
            for w in msg.lower().split():
                if w not in stop:
                    words.append(w)

    text = " ".join(words)

    
    if not text.strip():
        return None

    wc = WordCloud(
        width=500,
        height=500,
        min_font_size=10,
        background_color='white'
    )

    return wc.generate(text)
   

def most_common_words(selected_user,data):
    f=open("stopwords.txt","r")
    stop=f.read()
    if selected_user!='Users':
        data=data[data['user']==selected_user]
    temp=data[data['user']!='Notification']
    temp=temp[temp['message']!='<Media omitted>']
    words=[]
    for message in temp['message']:
       for word in message.lower().split():
           if word not in stop :
               words.append(word)
    return pd.DataFrame(Counter(words).most_common(20))

def  emoji_helper(selected_user,data):
    if selected_user!='Users':
        data=data[data['user']==selected_user]
    emojis=[]
    for message in data['message']:
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])
    return pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))

def time_line(selected_user,data):
    if selected_user!='Users':
        data=data[data['user']==selected_user]
    timeline=data.groupby(['month','year'])['message'].count().reset_index()
    timeline['month_time']=timeline['month']+'-'+timeline['year'].astype(str)
    return timeline.head(10)

def daily_timeline(selected_user,data):
    if selected_user!='Users':
        data=data[data['user']==selected_user]
    timeline=data.groupby(['day','month','year'])['message'].count().reset_index()
    timeline['daily_time']=timeline['day'].astype(str)+'-'+timeline['month'].astype(str)+'-'+timeline['year'].astype(str)
    
    return timeline.head(10)


def weekly_report(selected_user,data):
    if selected_user!='Users':
        data=data[data['user']==selected_user]
    return data['day_name'].value_counts()

def monthly_report(selected_user,data):
    if selected_user!='Users':
        data=data[data['user']==selected_user]
    return data['month'].value_counts()
    
