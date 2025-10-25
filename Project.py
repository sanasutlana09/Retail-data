#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd


# In[2]:


trxn= pd.read_csv('Retail_Data_Transactions.csv')


# In[3]:


trxn


# In[4]:


response= pd.read_csv('Retail_Data_Response.csv')


# In[5]:


response


# In[7]:


df= trxn.merge(response, on='customer_id', how='left')
df


# In[9]:


df.dtypes
df.shape
df.tail()


# In[10]:


df.describe()


# In[16]:


df.isnull().sum()


# In[17]:


df=df.dropna()
df


# In[19]:


df['trans_date']= pd.to_datetime(df['trans_date'])
df['response']= df['response'].astype('int64')


# In[20]:


df


# In[21]:


set(df['response'])


# In[22]:


df.dtypes


# In[42]:


from scipy import stats
import numpy as np

z_scores= np.abs(stats.zscore(df['tran_amount']))

threshold= 3                 

outliers= z_scores>threshold

print(df[outliers])


# In[41]:


from scipy import stats
import numpy as np

z_scores= np.abs(stats.zscore(df['response']))

threshold= 3                 

outliers= z_scores>threshold

print(df[outliers])


# In[45]:


import seaborn as sns
import matplotlib.pyplot as plt

sns.boxplot(x=df['response'])
plt.show()


# In[46]:


import seaborn as sns
import matplotlib.pyplot as plt

sns.boxplot(x=df['tran_amount'])
plt.show()


# In[52]:


df['month']= df['trans_date'].dt.month
df


# In[53]:


monthly_Sales= df.groupby('month')['tran_amount'].sum()
monthly_Sales= monthly_Sales.sort_values(ascending=False).reset_index()
monthly_Sales


# In[54]:


monthly_Sales= df.groupby('month')['tran_amount'].sum()
monthly_Sales= monthly_Sales.sort_values(ascending=False).reset_index().head(4)
monthly_Sales


# In[56]:


customer_counts= df['customer_id'].value_counts().reset_index()
customer_counts.columns=['customer_id','count']
customer_counts


# In[57]:


customer_counts= df['customer_id'].value_counts().reset_index()
customer_counts.columns=['customer_id','count']

top_5_cus= customer_counts.sort_values(by='count', ascending=False).head(5)
top_5_cus


# In[58]:


sns.barplot(x='customer_id',y='count',data=top_5_cus)


# In[60]:


customer_sales= df.groupby('customer_id')['tran_amount'].sum().reset_index()
customer_sales

top_5_sal=customer_sales.sort_values(by='tran_amount', ascending=False).head(5)
top_5_sal


# In[64]:


sns.barplot(x='customer_id',y='tran_amount',data=top_5_sal)


# In[12]:


import matplotlib.dates as mdates
import pandas as pd
import matplotlib.pyplot as plt

df['month_year'] = df['trans_date'].dt.to_period("M")
monthly_sales = df.groupby('month_year')['tran_amount'].sum()
monthly_sales.index = monthly_sales.index.to_timestamp()

plt.figure(figsize=(12,6))
plt.plot(monthly_sales.index, monthly_sales.values)

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
plt.gca().xaxis.set_major_locator(mdates.MonthLocator(interval=6))
plt.xlabel('Month-Year')
plt.ylabel('Sales')
plt.title('Monthly Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# In[13]:


df


# In[14]:


recency = df.groupby('customer_id')['trans_date'].max()

frequency = df.groupby('customer_id')['trans_date'].count()

monetary = df.groupby('customer_id')['tran_amount'].sum()

rfm = pd.DataFrame({'recency':recency, 'frequency':frequency, 'monetary':monetary})


# In[15]:


rfm


# In[16]:


def segment_customer(row):
    if row['recency'].year>=2012 and row['frequency']>=15 and row['monetary']>100:
        return 'P0'
    elif (2011<=row['recency'].year<2012) and (10<row['frequency']<15) and (500<=row['monetary']<=100):
        return 'P1'
    else:
        return 'P2'

rfm['Segment'] = rfm.apply(segment_customer, axis=1)


# In[17]:


rfm


# In[26]:


top_5_cus = monetary.sort_values(ascending=False).head(5).index
top_customers_df = df[df['customer_id'].isin(top_5_cus)]

top_customer_sales = top_customers_df.groupby(['customer_id','month_year'])['tran_amount'].sum().unstack(level=0)
top_customer_sales.plot(kind='line')


# In[28]:


df.to_csv('MainData.csv')


# In[29]:


rfm.to_csv('AddAnlys.csv')


# In[ ]:




