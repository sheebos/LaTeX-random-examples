from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text();s=s.replace('histogram: distribution shape (bin-dependent); scatter: relationship; empirical CDF: cumulative fractions/quantiles; box: compare groups.','histogram: shape/bins; scatter: relationship; empirical CDF: cumulative fraction/quantiles; box: group comparison.');p.write_text(s)
