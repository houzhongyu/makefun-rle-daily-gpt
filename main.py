import os
import re
open(max(os.scandir('/input')).path.replace('in','out'),'x').writelines((row and str(len(row) + 1)) + int(number or 1) * line for number, line, row in re.findall(r". |(\d*)(\D)(\2*)", open(max(os.scandir('/input'))).read()))