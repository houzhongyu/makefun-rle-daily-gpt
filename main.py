import os
import re
open('/output/'+ os.listdir('/input')[0][: -2]+'out','a').writelines((row and str(len(row) + 1)) + d* int(number or 1) for number, d, row in re.findall(r". |(\d*)(\D)(\2*)", open('/input/'+ os.listdir('/input')[0]).read()))