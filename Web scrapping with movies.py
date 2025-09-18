#!/usr/bin/env python
# coding: utf-8

# # Web scrapping

# In[2]:


import numpy as np 
import pandas as pd


# ### Ex: 1

# In[3]:


df = pd.read_html(r"https://en.wikipedia.org/wiki/List_of_Naruto_media")
df


# In[4]:


df[0]


# In[5]:


df[5]


# ## Ex: 2

# In[6]:


url = "https://www.imdb.com/chart/top/"


# In[7]:


df = pd.read_html(url)
df


# In[14]:


# !pip install requests


# In[16]:


# !pip install bs4


# In[18]:


# import libraries for web scrapping 
import requests as req # search data in url
from bs4 import BeautifulSoup as bs # filter the response 


# In[19]:


res = req.get(url) 
res


# In[20]:


res.content


# In[21]:


user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36"


# In[23]:


response = req.get(url, headers = {'User-AGent':user_agent})
response


# In[24]:


response.content


# In[25]:


soup = bs(response.content, 'html.parser')
soup


# In[26]:


# Extract name, year, duration, rating


# In[30]:


details = soup.find_all('div', class_='sc-29531a57-0 egasLR cli-children')
details


# In[31]:


len(details)


# In[49]:


# Movie name 
name = [i.div.a.text.split('. ')[1] for i in details]
name


# In[38]:


# year 
year = [i.span.text for i in details]
year


# In[42]:


# duration 
duration = [i.find('span').find_next('span').text for i in details]
duration


# In[45]:


# rating 
rating = [i.find('span', class_='ipc-rating-star--rating').text for i in details]
rating


# In[50]:


movie_df = pd.DataFrame({'Movie_name':name,
                        'Released Year':year, 
                        'Duration':duration, 
                        'Rating':rating})
movie_df


# In[51]:


movie_df.to_csv('IMBD_data.csv', index=False)


# In[ ]:




