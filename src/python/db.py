import json

class DeadByDaylight():
    PERKS = {
        'survivor': json.loads(open('scraping-dbd-perks/json/survivor_perks.json').read()),
        'killer':   json.loads(open('scraping-dbd-perks/json/killer-perks.json').read()),
    }
