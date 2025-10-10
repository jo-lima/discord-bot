import json

class DeadByDaylight():
    PERKS = {
        'survivor': json.loads(open('src/json/survivor_perks.json').read()),
        'killer':   json.loads(open('src/json/killer-perks.json').read()),
    }