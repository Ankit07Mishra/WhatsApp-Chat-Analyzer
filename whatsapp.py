import re 
import sys
import pandas as pd
import sys
# sys.stdout.reconfigure(encoding='utf-8')
def preprocess(data):
    data=data.replace('\u202f',' ')
    pattern = r'(\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s(?:AM|PM|am|pm))\s-\s'
    split_data=re.split(pattern,data)
    dates = []
    messages = []

    for i in range(1, len(split_data), 2):
        dates.append(split_data[i])
        messages.append(split_data[i + 1].strip())

    data=pd.DataFrame({'user_message':messages,'message_date':dates})
    data['full_message']=data['user_message']
    data[['user','message']]=data['user_message'].str.split(": ",n=1,expand=True)
    mask=data['message'].isna()
    data.loc[mask,'user']="Notification"
    data.loc[mask,'message']=data.loc[mask,'full_message']
    data.drop(columns=['full_message','user_message'],inplace=True)



    data['message_date']=pd.to_datetime(data['message_date'],format='%m/%d/%y, %I:%M %p')
    data['month']=data['message_date'].dt.month_name()
    data['day']=data['message_date'].dt.day
    data['year']=data['message_date'].dt.year
    data['day_name']=data['message_date'].dt.day_name()
    data.drop(columns=['message_date'],inplace=True)
    return data
        