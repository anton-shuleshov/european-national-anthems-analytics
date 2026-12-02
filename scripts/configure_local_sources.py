"""Configure existing Power BI project source paths for this local checkout.

Only the File.Contents argument in the listed TMDL files is changed.
The PBIX, source datasets, DAX, relationships and visuals are not changed.
Run after extracting or cloning the entire repository, before opening PBIP.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "EuropeanAnthems.SemanticModel/definition/tables"
SOURCES = {
    "belgie_words.tmdl": "data/belgie_words.csv",
    "duitsland_words.tmdl": "data/duitsland_words.csv",
    "frankrijk_words.tmdl": "data/frankrijk_words.csv",
    "nederland_words.tmdl": "data/nederland_words.csv"
}

def configure():
    replacements = []
    for table, source in SOURCES.items():
        path = MODEL / table
        data = (ROOT / source).resolve(strict=True)
        if not data.is_file() or not path.is_file():
            raise FileNotFoundError("Incomplete source project or dataset")
        text = path.read_bytes().decode("utf-8")
        # M string literals escape a double quote by doubling it.
        value = str(data).replace('"', '""')
        # M interprets #( as an escape sequence inside strings.
        value = value.replace("#(", "#(#)(")
        result, count = re.subn(r'File\.Contents\("(?:[^"]|"")*"\)',
                                lambda _: 'File.Contents("' + value + '")',
                                text)
        if count != 1:
            raise ValueError(f"{table}: expected exactly one local file source")
        replacements.append((path, result))
    for path, result in replacements:
        path.write_bytes(result.encode("utf-8"))
    print(f"Configured {len(replacements)} local data source(s). Open the PBIP in Power BI Desktop.")
    print("Local-only changes: do not commit machine-specific absolute paths.")

if __name__ == "__main__":
    configure()
