# Week 8: Read CSV marks and save a JSON summary.
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    csv_path = Path(folder) / "marks.csv"
    json_path = Path(folder) / "summary.json"

    csv_path.write_text(
        "name,mark\nSam,72\nAlex,absent\nRiley,68\n",
        encoding="utf-8",
    )

    total = 0
    count = 0
    skipped = 0

    with csv_path.open(encoding="utf-8", newline="") as csv_file:
        rows = csv.DictReader(csv_file)

        for row in rows:
            name = row["name"]

            try:
                mark = int(row["mark"])
            except ValueError:
                print("Skipped invalid mark for", name)
                skipped += 1
                continue

            print(name, "scored", mark)
            total += mark
            count += 1

    summary = {
        "marks_read": count,
        "skipped_rows": skipped,
        "total": total,
    }

    if count > 0:
        summary["average"] = round(total / count, 1)

    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("\nJSON report:")
    print(json_path.read_text(encoding="utf-8"))