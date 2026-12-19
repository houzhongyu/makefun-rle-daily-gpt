import os
import re
for row in os.listdir('/input'):
    rows = open('/output/'+row[:-2] +'out', 'w')
    for row in open('/input/'+row):
        for number, line, row in re.findall(r"(\d*)(\D)(\2*)", row[2:]): rows.write(str(len(row) + 1) + line if row else int(number or 1) * line)