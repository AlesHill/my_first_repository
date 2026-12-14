import csv
import html

import folium
import requests

query = '''[out:json][timeout:90];
nwr["tourism"="museum"](around:4000,59.9390,30.3158);
out center;'''

urls = [
    'https://maps.mail.ru/osm/tools/overpass/api/interpreter',
    'https://overpass-api.de/api/interpreter'
]


def get_osm_data():
    for url in urls:
        try:
            response = requests.post(url, data={'data': query}, timeout=120)
            response.raise_for_status()
            answer = response.json()
            if 'elements' in answer:
                return answer['elements']
            print('Ошибка Overpass:', answer.get('remark', 'Нет данных'))
        except (requests.RequestException, ValueError) as error:
            print('Сервер не ответил:', error)
    raise SystemExit('Не удалось получить данные с Overpass')


def get_museums(data):
    museums = []
    for element in data:
        tags = element.get('tags', {})
        point = element.get('center', element)
        if 'lat' not in point or 'lon' not in point:
            continue
        museums.append({
            'name': tags.get('name:ru', tags.get('name', 'Без названия')),
            'lat': point['lat'],
            'lon': point['lon'],
            'address': (tags.get('addr:street', '') + ' ' +
                        tags.get('addr:housenumber', '')).strip(),
            'website': tags.get('website', ''),
            'opening_hours': tags.get('opening_hours', ''),
            'type': element['type']
        })
    return museums


def build_map(museums):
    museum_map = folium.Map(location=[59.9390, 30.3158], zoom_start=13)
    for museum in museums:
        name = html.escape(museum['name'])
        address = html.escape(museum['address'])
        popup = name
        if address:
            popup += '<br>' + address
        folium.Marker(
            location=[museum['lat'], museum['lon']],
            popup=folium.Popup(popup, max_width=300),
            tooltip=name
        ).add_to(museum_map)
    museum_map.save('museums_spb.html')


def print_stats(museums):
    sites = 0
    hours = 0
    points = 0
    for museum in museums:
        if museum['website']:
            sites += 1
        if museum['opening_hours']:
            hours += 1
        if museum['type'] == 'node':
            points += 1
    print('Найдено музеев:', len(museums))
    print('Музеев, отмеченных точками:', points)
    print('Музеев, отмеченных контурами:', len(museums) - points)
    print('С указанным сайтом:', sites)
    print('С указанными часами работы:', hours)
    print('Файлы: museums_spb.csv, museums_spb.html')


def main():
    data = get_osm_data()
    museums = get_museums(data)
    if not museums:
        raise SystemExit('Музеи не найдены')

    with open('museums_spb.csv', 'w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=museums[0].keys())
        writer.writeheader()
        writer.writerows(museums)

    build_map(museums)
    print_stats(museums)


if __name__ == '__main__':
    main()
