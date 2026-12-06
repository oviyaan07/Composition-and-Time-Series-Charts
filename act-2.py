import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Weather Dataset.csv')

print(data.head(5))

month_data=data.groupby('month').mean(numeric_only=True)
print(month_data)

month_data=month_data.reset_index()

month_data.plot.area(x='month', y='Humidity', alpha=0.6)
plt.title('Humidity by Month')
plt.xlabel('Month')
plt.ylabel('Humidity')
plt.show()

plt.plot(data['Temperature (C)'])
plt.title('Temperature by Day')
plt.xlabel('Day')
plt.ylabel('Temperature (C)')
plt.show()