import eng,json
M={'esp':dict(n='07-eastern-state-penitentiary',title='The Prison Where Nobody Was Allowed to Speak (1829)',
d="""They gave every prisoner heat, running water and a skylight. Then they took away every human voice. This is the story of Eastern State Penitentiary in Philadelphia: a prison built out of kindness that Charles Dickens called worse than torture, copied more than 300 times around the world, home to Al Capone, and the place where twelve men walked out through a 97-foot tunnel one spring morning in 1945.""",
c="""Photos and prints: Library of Congress (Historic American Buildings Survey; Carol M. Highsmith Archive; Bernard Gotfryd; Popular Graphic Arts), public domain / no known restrictions. The tunnel diagram is our own, not to scale.
Sources: easternstate.org, Encyclopedia of Greater Philadelphia, Wikipedia; Charles Dickens, American Notes (1842).""",
t=['Eastern State Penitentiary','abandoned prison','prison history','Philadelphia history','Al Capone cell','Willie Sutton','prison escape tunnel','solitary confinement history','history documentary','abandoned buildings','American history','building history','Charles Dickens'],h='#history #abandoned #prison #documentary',date='2026-12-26'),
'clark':dict(n='08-clark-mansion-huguette',title='The 121-Room Mansion New York Demolished After 16 Years',
d="""William A. Clark spent about seven million dollars on the biggest private house in New York: 121 rooms, 31 bathrooms, four art galleries. It stood for sixteen years. His daughter Huguette grew up inside it, inherited a fortune, bought three magnificent homes, and then lived for twenty years in a small hospital room, by choice. This is the story of the copper king, his palace on Fifth Avenue, and the heiress who disappeared.""",
c="""Photos: Library of Congress (Harris & Ewing; Detroit Publishing Co.; FSA/OWI; Carol M. Highsmith Archive; Carl Van Vechten), public domain / no known restrictions. Paintings: National Gallery of Art, Washington (open access). Some photographs are illustrative and labelled as such.
Sources: Wikipedia (William A. Clark House, Huguette Clark), Messy Nessy Chic article on the Clark mansions.""",
t=['Huguette Clark','William A Clark','Clark mansion','Fifth Avenue mansions','Gilded Age','lost mansions','demolished mansions','old money','New York history','Empty Mansions','Copper King','history documentary','building history'],h='#gildedage #history #newyork #mansion',date='2026-12-27'),
'widener':dict(n='09-lynnewood-hall-widener',title='The 110-Room Palace That Lost Its Heirs on the Titanic',
d="""On the night of April 14, 1912, a Philadelphia family gave a dinner on the Titanic with the captain as guest of honour. Hours later, the host and his son were gone. The house they were sailing home to, Lynnewood Hall, had 110 rooms and walls covered in Raphael, Rembrandt and Vermeer. This is the story of the butcher who built it, the night that broke it, the preacher who sold it piece by piece, and the last chance to save it.""",
c="""Photos: Library of Congress (Historic American Buildings Survey; Bain News Service; Detroit Publishing Co.; FSA/OWI), public domain / no known restrictions. Paintings: Widener Collection, National Gallery of Art, Washington (open access). Francis Bacon's Essaies (1598) and Captain Smith's portrait (1912): Internet Archive.
Sources: Harvard Magazine (2019), Abandoned (abandonedonline.net), Wikipedia (Lynnewood Hall, Widener family).""",
t=['Lynnewood Hall','Widener family','Titanic','Harry Elkins Widener','Gilded Age mansion','abandoned mansion','Widener Library','old money','Philadelphia history','Titanic victims','history documentary','building history','lost mansions'],h='#titanic #gildedage #history #mansion',date='2026-12-28')}
o={}
for v,m in M.items():
    T,voz,_,chs,tot=eng.plan(v); L=['00:00 Intro']
    for t,_,(a,b) in chs: L.append(f'{int(t)//60:02d}:{int(t)%60:02d} {b} ({'907 Fifth Avenue' if a=='907' else a.title()})')
    o[v]=dict(m,desc=m['d']+'\n\nSubscribe to Atlas Works for the stories buildings try to hide.\n\nCHAPTERS\n'+'\n'.join(L)+'\n\n'+m['c']+'\nNarration: AI voice. Music: original.\n\n'+m['h'],dur=tot); assert len(m['title'])<=70,len(m['title'])
    print(v,round(tot),len(o[v]['desc'])); print('\n'.join(L))
json.dump(o,open('meta.json','w'))
