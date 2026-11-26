import zipfile
from collections import defaultdict

z = zipfile.ZipFile(r"data/raw/SWiM3/SWiM3_dataset.zip")
groups = defaultdict(lambda: defaultdict(set))

for n in z.namelist():
    if "/Splitted_Dataset/" not in n or "/images/" not in n:
        continue
    if not n.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    parts = n.split("/")
    split = parts[-3]
    filename = parts[-1]
    base = filename.rsplit(".", 1)[0]

    is_aug = "_aug" in base
    if is_aug:
        base = base.rsplit("_aug", 1)[0]

    groups[base][split].add("aug" if is_aug else "original")

multi_split = [g for g in groups.values() if len(g) > 1]
multi_with_aug = [
    g for g in groups.values()
    if len(g) > 1 and any("aug" in types for types in g.values())
]
multi_original = [
    g for g in groups.values()
    if len(g) > 1 and sum("original" in types for types in g.values()) > 1
]

print("Groups across multiple splits:", len(multi_split))
print("Multi-split groups containing augmentation:", len(multi_with_aug))
print("Multi-split groups with original in multiple splits:", len(multi_original))
