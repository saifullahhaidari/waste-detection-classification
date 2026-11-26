import zipfile
from collections import defaultdict

z = zipfile.ZipFile(r"data/raw/SWiM3/SWiM3_dataset.zip")
splits = ["train", "valid", "test"]
groups = defaultdict(set)

for n in z.namelist():
    if "/Splitted_Dataset/" not in n or "/images/" not in n:
        continue
    if not n.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    parts = n.split("/")
    split = parts[-3]
    filename = parts[-1]

    base = filename.rsplit(".", 1)[0]
    if "_aug" in base:
        base = base.rsplit("_aug", 1)[0]

    groups[base].add(split)

leaks = {k:v for k,v in groups.items() if len(v)>1}

print("Unique image base groups:", len(groups))
print("Groups appearing in multiple splits:", len(leaks))
for name, splitset in list(leaks.items())[:30]:
    print(name, sorted(splitset))
