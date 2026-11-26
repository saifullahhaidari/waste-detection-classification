import zipfile
from collections import Counter

zip_path = r"data/raw/SWiM3/SWiM3_dataset.zip"
z = zipfile.ZipFile(zip_path)

splits = ["train", "valid", "test"]
classes = {0: "Plastic", 1: "Paper", 2: "Metal"}

for split in splits:
    files = [
        n for n in z.namelist()
        if f"/Splitted_Dataset/{split}/labels/" in n
        and n.endswith(".txt")
        and "_aug" not in n.split("/")[-1]
    ]

    object_counts = Counter()
    image_counts = Counter()
    total_images = 0

    for name in files:
        content = z.read(name).decode("utf-8").strip()
        if not content:
            continue

        total_images += 1
        image_classes = set()

        for line in content.splitlines():
            parts = line.split()
            if len(parts) >= 5:
                cid = int(parts[0])
                object_counts[cid] += 1
                image_classes.add(cid)

        for cid in image_classes:
            image_counts[cid] += 1

    print(f"\n--- {split.upper()} ---")
    print("Images with labels:", total_images)
    for cid, name in classes.items():
        print(f"{name}: {object_counts[cid]} objects | {image_counts[cid]} images")
