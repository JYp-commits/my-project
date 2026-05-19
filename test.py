import json
import os
if os.path.exists('data.json'):
    with open('data.json', 'r+', encoding='utf-8') as f:
        data = json.load(f)
        name = data('name')
    print(name)
