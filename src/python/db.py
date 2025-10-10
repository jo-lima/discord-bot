import json

class DeadByDaylight():
    PERKS = {
        'survivor': json.loads(open('src/json/survivor_perks.json', encoding='utf8').read()),
        'killer':   json.loads(open('src/json/killer-perks.json', encoding='utf8').read()),
    }