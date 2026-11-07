import json
from pathlib import Path
R=Path('D:/history-indian-subcontinent')
O=R/'production/generated/validation/prototypeB_story_v6_20261107'
shots=[
('S01',12,'A CITY WE CAN SEE','How much of a city can we understand when we cannot read its words? The Indus civilization leaves us buildings, objects, and questions.','C001,C005'),
('S02',16,'ENTER THE STREET','At Mohenjo-daro, streets, brick buildings, wells and drains survive in the archaeological record. This street is an illustrative reconstruction. Its surfaces and passing figure help us imagine a living place.','C001,C007,C008'),
('S03',16,'SHARED PROPORTIONS','Look closely at the bricks. Excavated examples show recurring proportions, close to one, two, four. Sizes varied across places and periods. Shared standards reveal coordination, without telling us exactly how it was organized.','C002,C009'),
('S04',26,'BENEATH THE STREET','The engineering becomes clearer below the surface. Wells supplied water. Bathing platforms could drain towards larger street channels, many normally covered. Settling features could collect sediment for removal. Here, lifting the covers is an explanatory device. This is a representative arrangement, not one intact excavated system, and not proof of a modern sewer network.','C004'),
('S05',16,'MAKING AND MEASURING','Beyond the street, small objects reveal another kind of order. Stone weights point to shared measurement practices. Bead making and other crafts connect this urban world to production and exchange.','C003,C006'),
('S06',16,'WORDS WE CANNOT READ','Then there are the seals. This is an actual steatite seal in the Cleveland Museum of Art, dated to about two thousand BCE. Above the animal are signs of a script that remains undeciphered.','C005'),
('S07',12,'EVIDENCE / RECONSTRUCTION / UNKNOWN','We can reconstruct parts of their physical world more confidently than we can read their words. The objects survive. Their full meaning remains beyond our reach.','C005,C008')]
data=[]
assert not (O/'story.json').exists(), 'Preserve existing story output'
assert not any((O/f'{s[0]}_voice.txt').exists() for s in shots), 'Preserve existing voice text'
for sid,dur,title,voice,claims in shots:
 with (O/f'{sid}_voice.txt').open('x',encoding='utf-8') as h:h.write(voice)
 data.append(dict(id=sid,minimum_seconds=dur,title=title,narration=voice,claims=claims))
with (O/'story.json').open('x',encoding='utf-8') as h:json.dump(data,h,indent=2)
print('Prepared seven draft narration segments')
