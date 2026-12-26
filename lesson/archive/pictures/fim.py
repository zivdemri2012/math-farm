import sys,csv,re
pat=re.compile(r'(dog|puppy|cat|kitten|cow|cattle|calf|rabbit|bunny).{0,40}(sunset|cake|dusk|golden hour|meadow|pasture|agility)|(sunset|cake|dusk|golden hour).{0,40}(dog|puppy|cat|kitten|cow|cattle|calf|rabbit|bunny)|bone.?(cake|cookie|biscuit)|dog (treat|biscuit)|fish.?(cake|shaped)|apple (pie|cake|tart)|strawberry (cake|tart|shortcake)|bow.?tie|cow.?bell|gold medal|yarn|graduation cap|mortarboard|chef.?s? hat|police (hat|cap)|fire.?(man|fighter)?.?helmet|wizard hat|witch.?s? hat|pirate hat|santa hat|beret|baseball cap|party hat|straw hat|flower (crown|wreath)|daisy chain|dog collar|cat collar|jingle bell|raincoat',re.I)
out=csv.writer(open('train-t.csv','w'));n=0
for r in csv.reader(sys.stdin):
    n+=1
    if len(r)>7 and pat.search(r[7]): out.writerow(r)
print(n)
