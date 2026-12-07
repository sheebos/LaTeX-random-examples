import pymupdf
for name in ['20261015_to_20261029_Statistics-1','2026_09_08_2026_09_10_AI_Fluency']:
 d=pymupdf.open('Stats_Cheat_sheet/'+name+'.pdf');print(name)
 for i,p in enumerate(d):
  lines=[x.strip() for x in p.get_text().splitlines() if x.strip() and 'ENGR 701' not in x and not x.startswith('|')]
  print(str(i+1)+': '+' / '.join(lines[:3]))
