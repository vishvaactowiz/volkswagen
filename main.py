from parse import * 
from concurrent.futures import ThreadPoolExecutor
import json
from db import *

create_db()

car_api ='https://v3-111-2.gsl.feature-app.io/bff/car/get?key=R0JSNzcwMTIwMzcwNTIzMjAyNA%3D&country=GB&endpoint=%7B%22endpoint%22%3A%7B%22type%22%3A%22publish%22%2C%22country%22%3A%22gb%22%2C%22language%22%3A%22en%22%2C%22content%22%3A%22onehub_pkw%22%2C%22envName%22%3A%22prod%22%2C%22testScenarioId%22%3Anull%7D%2C%22signature%22%3A%22ZWQcGYMemGx1hkFO4sq%2FvKJYYBJSVGPXQR7rMDs6BpE%3D%22%7D&language=en&market=passenger&oneapiKey=nOqkwPxxu8ViK9aaHvTkglzVZAlX4yIx&dataVersion=640B4505742CCF6F343556C288EFEC22'


page_api = 'https://v3-111-2.gsl.feature-app.io/bff/car/search'


params = {
        't_manuf': 'BQ',
        't_reserved': 'false',
        'sort': 'DATE_OFFER',
        'sortdirection': 'ASC',
        'pageitems': '12',
        'page': '1',
        'country': 'GB',
        'endpoint': '{"endpoint":{"type":"publish","country":"gb","language":"en","content":"onehub_pkw","envName":"prod","testScenarioId":null},"signature":"ZWQcGYMemGx1hkFO4sq/vKJYYBJSVGPXQR7rMDs6BpE="}',
        'language': 'en',
        'market': 'passenger',
        'oneapiKey': 'nOqkwPxxu8ViK9aaHvTkglzVZAlX4yIx',
        'dataVersion': '640B4505742CCF6F343556C288EFEC22',
    }
pagedata = json.loads(request('https://v3-111-2.gsl.feature-app.io/bff/car/search',params))
lastindex = pagedata.get("meta").get("pageMax")


with ThreadPoolExecutor(max_workers=5) as e:
    e.map(get_all_cars,range(lastindex))
volks_vagon = []
with ThreadPoolExecutor(max_workers=5) as e:
    result = e.map(car_data,keys)
    row = []
    for r in result:
        volks_vagon.append(r)
        row.append((
            r.get('car_type'),
            r.get('car_name'),
            r.get('sub_title'),
            r.get('capacity'),
            json.dumps(r.get('delers')),
            r.get('fule'),
            r.get('color'),
            json.dumps(r.get('images')),
            r.get('price'),
            r.get('price_unit'),
            json.dumps(r.get('vehicle_data')),
            json.dumps(r.get('equipment')),
            json.dumps(r.get('finance')),
        ))

        if len(row) == 100:
            insert_data(row)



with open('final.json','w',encoding='utf-8') as f:
    json.dump(volks_vagon,f,indent=4,default=str)