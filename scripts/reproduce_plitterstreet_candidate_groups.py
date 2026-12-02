import json
import re
from pathlib import Path, PurePosixPath
from collections import defaultdict, Counter

ROOT = Path("data/raw/pLitterStreet/extracted/annotations/10_class_splits")
OUT = Path("reports/plitterstreet_candidate_group_reproduction")
SPLITS = ("train", "val", "test")

THAI_REGIONS = {"Chiangrai_2021", "Rangsit_2021", "Taladthai_2021"}
PREFIX_REGIONS = {"Hanwella_2022", "Mawanella_2022", "Ubon_2022"}

UNMATCHED_MEKONG = {
    "15827077730558065475701396371366.jpg",
    "15815000845138764992574294229303.jpg",
}

def normalized_parts(image):
    raw = image.get("path") or image.get("file_name") or ""
    parts = [p for p in PurePosixPath(raw.replace("\\", "/")).parts
             if p not in ("/", "", "datasets")]
    return parts

def candidate_group(image, unmatched_policy):
    parts = normalized_parts(image)
    if len(parts) < 2:
        return f"UNRESOLVED/{image.get('file_name', image.get('id'))}"

    filename = parts[-1]
    region_index = next(
        (i for i, part in enumerate(parts)
         if part in THAI_REGIONS | PREFIX_REGIONS | {"Mekong_2020"}),
        None
    )
    if region_index is None:
        return f"UNRESOLVED/{parts[0]}/{filename}"

    region = parts[region_index]

    if region in THAI_REGIONS:
        directories = [
            p for p in parts[region_index + 1:-1]
            if p.upper() != "FPN"
        ]
        if directories:
            return f"{region}/{directories[0]}"
        return f"{region}/UNRESOLVED/{filename}"

    if region in PREFIX_REGIONS:
        match = re.match(r"^(.+)_\d+\.[^.]+$", filename)
        if match:
            return f"{region}/{match.group(1)}"
        return f"{region}/UNRESOLVED/{filename}"

    if region == "Mekong_2020":
        match = re.match(r"^(ATT\d+)_", filename, re.IGNORECASE)
        if match:
            return f"{region}/{match.group(1).upper()}"
        if unmatched_policy == "singleton":
            return f"{region}/UNMATCHED/{filename}"
        return None

    return f"UNRESOLVED/{region}/{filename}"

def load_splits():
    loaded = {}
    for split in SPLITS:
        path = ROOT / f"annotations_{split}.json"
        if not path.is_file():
            raise FileNotFoundError(path)
        data = json.loads(path.read_text(encoding="utf-8"))
        loaded[split] = data
    return loaded

def calculate(loaded, unmatched_policy):
    membership = defaultdict(set)
    split_group_counts = {}
    unresolved = []
    image_counts = {}

    for split, data in loaded.items():
        image_counts[split] = len(data.get("images", []))
        groups_in_split = set()

        for image in data.get("images", []):
            group = candidate_group(image, unmatched_policy)
            if group is None:
                continue
            groups_in_split.add(group)
            membership[group].add(split)
            if "UNRESOLVED" in group:
                unresolved.append({
                    "split": split,
                    "image_id": image.get("id"),
                    "file_name": image.get("file_name"),
                    "path": image.get("path"),
                    "candidate_group": group,
                })

        split_group_counts[split] = len(groups_in_split)

    categories = Counter(
        "+".join(s for s in SPLITS if s in present)
        for present in membership.values()
    )
    overlap_groups = {
        group: sorted(present)
        for group, present in membership.items()
        if len(present) > 1
    }

    return {
        "policy": unmatched_policy,
        "image_counts": image_counts,
        "unique_groups": len(membership),
        "groups_per_split": split_group_counts,
        "membership_counts": dict(categories),
        "multi_split_groups": len(overlap_groups),
        "overlap_groups": overlap_groups,
        "unresolved": unresolved,
        "unmatched_mekong_singletons": sorted(
            group for group in membership
            if "/UNMATCHED/" in group
        ),
    }

def main():
    loaded = load_splits()
    results = {
        policy: calculate(loaded, policy)
        for policy in ("exclude", "singleton")
    }

    OUT.mkdir(parents=True, exist_ok=True)
    json_path = OUT / "candidate_group_reproduction.json"
    md_path = OUT / "candidate_group_reproduction.md"

    json_path.write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    lines = [
        "# pLitterStreet Candidate-Group Reproduction",
        "",
        "Read-only reproduction from official Train/Validation/Test JSON files.",
        "Candidate groups are path/filename-derived, not verified recording IDs.",
        "",
        "| Metric | Exclude unmatched | Singleton unmatched |",
        "|---|---:|---:|",
    ]

    for key, label in (
        ("unique_groups", "Unique candidate groups"),
        ("multi_split_groups", "Groups in multiple splits"),
    ):
        lines.append(
            f"| {label} | {results['exclude'][key]} | "
            f"{results['singleton'][key]} |"
        )

    lines += ["", "## Groups per split", "",
              "| Split | Exclude unmatched | Singleton unmatched |",
              "|---|---:|---:|"]
    for split in SPLITS:
        lines.append(
            f"| {split} | {results['exclude']['groups_per_split'][split]} "
            f"| {results['singleton']['groups_per_split'][split]} |"
        )

    lines += ["", "## Membership counts", "",
              "| Membership | Exclude unmatched | Singleton unmatched |",
              "|---|---:|---:|"]
    all_keys = sorted(
        set(results["exclude"]["membership_counts"])
        | set(results["singleton"]["membership_counts"])
    )
    for key in all_keys:
        a = results["exclude"]["membership_counts"].get(key, 0)
        b = results["singleton"]["membership_counts"].get(key, 0)
        lines.append(f"| {key} | {a} | {b} |")

    lines += [
        "",
        "## Unmatched Mekong filenames",
        "",
    ]
    for name in sorted(UNMATCHED_MEKONG):
        lines.append(f"- `{name}`")

    lines += [
        "",
        "## Integrity notes",
        "",
        "- No source images, annotations, split assignments, or weights were modified.",
        "- The exclude policy omits Mekong images without an ATT prefix.",
        "- The singleton policy assigns each unmatched filename its own candidate group.",
        "- Candidate-group overlap is not proof of recording-level leakage.",
        "",
    ]
    md_path.write_text("\n".join(lines), encoding="utf-8")

    print("IMAGE COUNTS:", results["exclude"]["image_counts"])
    for policy in ("exclude", "singleton"):
        result = results[policy]
        print(f"\nPOLICY: {policy}")
        print("Unique groups:", result["unique_groups"])
        print("Groups per split:", result["groups_per_split"])
        print("Membership:", result["membership_counts"])
        print("Multi-split groups:", result["multi_split_groups"])
        print("Unresolved images:", len(result["unresolved"]))

    print("\nJSON:", json_path)
    print("REPORT:", md_path)

if __name__ == "__main__":
    main()
