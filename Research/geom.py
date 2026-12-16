import json
D=20037508.342789244
def pixel(pt):
 x,y=pt[:2];return [round(((x+D)*32768/D-11248)*256,2),round(((D-y)*32768/D-26136)*256,2)]
def lines(n):return [[pixel(pt) for pt in line] for f in json.load(open('roads'))['features'] if n in str(f['attributes']['FullName']) for line in f['geometry']['paths']]
for l in lines('Waldorf'):print(l[0],l[-1],l[::7])
