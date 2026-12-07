import pymupdf
p=pymupdf.open('Stats_Cheat_sheet/20261015_to_20261029_Statistics-1.pdf')
for i in [5,6,7,8,9,10,11,12,13,14,15,17,21,23,25,35,40,44,45,46,47,48,49,50,52,56,57,58,59,77,94,107,110,111,112,113,125]:
 print('=== SLIDE',i+1,'===');print(p[i].get_text())
