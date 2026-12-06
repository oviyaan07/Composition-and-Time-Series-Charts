import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data=pd.read_csv('gapminder(2007).csv')

print(data.head(5))

continent_data=data.groupby('continent').size()
print(continent_data)

continent_data.plot(kind='pie', autopct='%.2f')
plt.title('Distribution of Countries by Continent')
plt.ylabel('Number of Countries')
plt.show()

plt.figure(figsize=(7,7))
plt.pie(continent_data, autopct='%.2f', labels=continent_data.index, labeldistance=1.15, wedgeprops={'linewidth': 2, 'edgecolor': 'white'})
plt.title('Distribution of Countries by Continent')
plt.show()