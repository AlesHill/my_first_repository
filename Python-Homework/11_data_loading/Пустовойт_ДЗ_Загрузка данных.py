#Задание 16.6
import json

from plotly import offline
from plotly.graph_objs import Layout

filename = 'data/eq_data_30_day_m1.json'
with open(filename, encoding='utf-8') as file:
    all_eq_data = json.load(file)

all_eq_dicts = all_eq_data['features']

mags = []
lons = []
lats = []
hover_texts = []

for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    hover_texts.append(eq_dict['properties']['title'])

sizes = []
for mag in mags:
    sizes.append(5 * mag)

data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': hover_texts,
    'marker': {
        'size': sizes,
        'color': mags,
        'colorscale': 'Viridis',
        'reversescale': True,
        'colorbar': {'title': 'Магнитуда'}
    }
}]

my_layout = Layout(title='Землетрясения в мире')
fig = {'data': data, 'layout': my_layout}

offline.plot(fig, filename='Задание_16_6.html')

#Задание 16.7
import json

from plotly import offline
from plotly.graph_objs import Layout

filename = 'data/eq_data_30_day_m1.json'
with open(filename, encoding='utf-8') as file:
    all_eq_data = json.load(file)

title = all_eq_data['metadata']['title']
all_eq_dicts = all_eq_data['features']

mags = []
lons = []
lats = []
hover_texts = []

for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    hover_texts.append(eq_dict['properties']['title'])

sizes = []
for mag in mags:
    sizes.append(5 * mag)

data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': hover_texts,
    'marker': {
        'size': sizes,
        'color': mags,
        'colorscale': 'Viridis',
        'reversescale': True,
        'colorbar': {'title': 'Магнитуда'}
    }
}]

my_layout = Layout(title=title)
fig = {'data': data, 'layout': my_layout}

offline.plot(fig, filename='Задание_16_7.html')

