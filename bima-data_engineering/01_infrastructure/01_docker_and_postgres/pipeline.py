import sys
import pandas as pd

# mencetak argumen
print(sys.argv)

# argumen 0 : nama file
# argumen 1 : argumen pertama yang sebenarnya diperlukan
day = sys.argv[1]

print(f'Job finished successfully for day = {day}')