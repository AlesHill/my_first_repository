import csv
from datetime import datetime

import matplotlib.pyplot as plt

filename = 'data/sitka_weather_2018_simple.csv'

with open(filename, encoding='utf-8') as file:
    reader = csv.reader(file)
    header_row = next(reader)
    date_index = header_row.index('DATE')
    prcp_index = header_row.index('PRCP')

    dates = []
    precipitation = []

    for row in reader:
        current_date = datetime.strptime(row[date_index], '%Y-%m-%d')
        rain = float(row[prcp_index])
        dates.append(current_date)
        precipitation.append(rain)

fig, ax = plt.subplots()
ax.plot(dates, precipitation, c='blue')
ax.set_title('Осадки в Ситке за 2018 год', fontsize=18)
ax.set_xlabel('Дата')
ax.set_ylabel('Осадки (дюймы)')
fig.autofmt_xdate()
plt.show()