import csv

import os

with open("instance.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
       os.system(f"echo creating {row['instance_name]} with {row['instance_type]}") 
