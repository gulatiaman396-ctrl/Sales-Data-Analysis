#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\ADMIN\Desktop\my python projects\sales_data_analysis\Sales-Export_2019-2020.csv")
df.head()
df.shape
df.columns
df.info()
df.describe()
df.isnull().sum()
df.duplicated().sum()


# In[3]:


df.to_csv("Sales_Cleaned.csv", index=False)


# In[4]:


df.nunique()


# In[8]:


df.columns


# In[9]:


df.columns = df.columns.str.strip()


# In[10]:


df.columns


# In[11]:


df.info()


# In[12]:


df["order_value_EUR"].head(10)


# In[13]:


df["date"].head(10)


# In[14]:


df["order_value_EUR"] = df["order_value_EUR"].str.replace(",", "", regex=False).astype(float)


# In[15]:


df.info()


# In[16]:


df["date"] = pd.to_datetime(df["date"])


# In[17]:


df.info()


# In[18]:


print("Number of Rows :", df.shape[0])
print("Number of Columns :", df.shape[1])


# In[19]:


df.describe()


# In[20]:


df.nunique()


# In[21]:


total_cost = df["cost"].sum()

print("Total Cost:", total_cost)


# In[22]:


average_order = df["order_value_EUR"].mean()

print("Average Order Value:", average_order)


# In[23]:


highest_order = df["order_value_EUR"].max()

print("Highest Order:", highest_order)


# In[24]:


lowest_order = df["order_value_EUR"].min()

print("Lowest Order:", lowest_order)


# In[25]:


df["country"].value_counts()
country_sales = df.groupby("country")["order_value_EUR"].sum().sort_values(ascending=False)

country_sales
country_sales.plot(kind="bar", figsize=(10,5))

plt.title("Sales by Country")
plt.xlabel("Country")
plt.ylabel("Sales (EUR)")
plt.xticks(rotation=45)

plt.show()


# In[26]:


category_sales = df.groupby("category")["order_value_EUR"].sum().sort_values(ascending=False)

category_sales
category_sales.plot(kind="bar", figsize=(8,5))

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales (EUR)")

plt.show()


# In[27]:


device_sales = df.groupby("device_type")["order_value_EUR"].sum().sort_values(ascending=False)

device_sales
device_sales.plot(kind="pie", autopct="%1.1f%%", figsize=(6,6))

plt.title("Sales by Device Type")
plt.ylabel("")

plt.show()


# In[29]:


manager_sales = df.groupby("sales_manager")["order_value_EUR"].sum().sort_values(ascending=False)

manager_sales
manager_sales.plot(kind="bar", figsize=(8,5))

plt.title("Sales by Sales Manager")
plt.xlabel("Sales Manager")
plt.ylabel("Sales (EUR)")

plt.show()


# In[30]:


rep_sales = df.groupby("sales_rep")["order_value_EUR"].sum().sort_values(ascending=False)

rep_sales
rep_sales.plot(kind="bar", figsize=(10,5))

plt.title("Sales by Sales Representative")
plt.xlabel("Sales Representative")
plt.ylabel("Sales (EUR)")
plt.xticks(rotation=45)

plt.show()


# In[31]:


top_customers = (
    df.groupby("customer_name")["order_value_EUR"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

top_customers
top_customers.plot(kind="bar", figsize=(10,5))

plt.title("Top 10 Customers")
plt.xlabel("Customer Name")
plt.ylabel("Sales (EUR)")
plt.xticks(rotation=45)

plt.show()


# In[32]:


df["Year"] = df["date"].dt.year
df["Month"] = df["date"].dt.month_name()
df.head()


# In[33]:


yearly_sales = df.groupby("Year")["order_value_EUR"].sum()

print(yearly_sales)
yearly_sales.plot(kind="bar", figsize=(6,5))

plt.title("Yearly Sales")
plt.xlabel("Year")
plt.ylabel("Sales (EUR)")
plt.show()


# In[34]:


month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly_sales = df.groupby("Month")["order_value_EUR"].sum()

monthly_sales = monthly_sales.reindex(month_order)

print(monthly_sales)
monthly_sales.plot(kind="line", marker="o", figsize=(10,5))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (EUR)")
plt.grid(True)

plt.show()


# In[35]:


plt.figure(figsize=(8,5))

plt.hist(df["order_value_EUR"], bins=20)

plt.title("Distribution of Order Value")
plt.xlabel("Order Value (EUR)")
plt.ylabel("Frequency")

plt.show()


# In[36]:


plt.figure(figsize=(8,5))

plt.boxplot(df["order_value_EUR"])

plt.title("Box Plot of Order Value")

plt.show()


# In[37]:


plt.figure(figsize=(8,5))

plt.scatter(df["cost"], df["order_value_EUR"])

plt.title("Cost vs Order Value")
plt.xlabel("Cost")
plt.ylabel("Order Value (EUR)")

plt.show()


# In[ ]:




