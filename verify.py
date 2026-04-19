# a script to help me check for mistakes in the raw data
# by making it more visible

import json

with open('jlpt-n2/語彙.json') as file:
    data = json.load(file)

print('<html><body><table><tr><th>ja</th><th>ja-ruby</th><th>page</th></tr>',end='')

for o in data:
    print('<tr><td>' + str(o.get('ja')) + '</td><td>' + str(o.get('ja-ruby', '')) + '</td><td>' + str(o.get('page')) + '</td></tr>',end='')

print('</table></body></html>')
