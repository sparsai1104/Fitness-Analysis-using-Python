#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# In[7]:


data = pd.read_csv('C:/Users/asus/Downloads/fitness analysis(in).csv')
data.head()


# In[33]:


data.columns = data.columns.str.strip()
data.columns = data.columns.str.lower()
data = data.drop_duplicates()
data = data.fillna(0)
if 'your_gender' in data.columns:
    data['your_gender'] = data['your_gender'].replace({
        'male': 'Male',
        'female': 'Female',
        'm': 'Male',
        'f': 'Female'
    })
for col in data.columns:
    data[col] = data[col].replace({
        'yes': 'Yes',
        'no': 'No'
    })
if 'your_age' in data.columns:
    data['your_age'] = pd.to_numeric(data['your_age'], errors='coerce')
data.info()
print(data.columns)
data.to_csv("cleaned_fitness_data.csv", index=False)


# In[32]:


data = pd.read_csv('C:/Users/asus/cleaned_fitness_data.csv')
data.head()


# In[51]:


print( "Total candidates: ", data['your name'].count())

healthy_count = (data['how healthy do you consider yourself?'] >= 3).sum()
unhealthy_count = (data['how healthy do you consider yourself?'] <= 3).sum()
print("Number of healthy people:", healthy_count)
print("Number of unhealthy people:", unhealthy_count)
print(data['your gender'].value_counts())
print(data['how do you describe your current level of fitness ?'].value_counts())


# In[98]:


health_status = data.groupby('your gender')['how healthy do you consider yourself?'].count()
health_status.plot(kind='pie', autopct='%1.1f%%')
plt.title('Gender Wise Health Status')

plt.show()


# In[122]:


health_status = data.groupby('your gender')['how healthy do you consider yourself?'].value_counts()
health_status.plot(kind='bar')
plt.title('Age Wise Health Status')
plt.ylabel('Healthy count')
plt.xlabel('Gender')
plt.show()


# In[126]:


exercise = data.groupby('your gender')['what time if the day do you prefer to exercise?'].value_counts()
exercise.plot(kind='pie',autopct='%1.1f%%')
plt.title('Prefered exercise time')
#plt.ylabel('Exercise time')
#plt.xlabel('Gender')
plt.show()


# In[109]:


fitness = data.groupby('your gender')['how do you describe your current level of fitness ?'].value_counts()
fitness.plot(kind='bar')
plt.title('Fitness Status')
plt.ylabel('Fitness Level')
plt.xlabel('Gender')
plt.show()


# In[5]:


equipment_count = data['have you ever purchased a fitness equipment?'].value_counts()

equipment_count.plot(kind='pie',autopct='%1.1f%%')

plt.title('Fitness Equipment Purchase')
#plt.xlabel('Response')
#plt.ylabel('Number of People')

plt.show()


# In[ ]:




