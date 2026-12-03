"""Read-only portfolio checks; no changes to historical reports or source data."""
import csv,json,re,shutil,tempfile,subprocess,sys
from pathlib import Path
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1]
def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))
def archive(path,required):
    with ZipFile(path) as z:
        assert z.testzip() is None, path.name
        assert all(k in z.namelist() for k in required), path.name
archive(ROOT/"EuropeanAnthems.pbix",["DataModel"])
for p in []:
    archive(ROOT/p,["xl/workbook.xml","[Content_Types].xml"])
entry=read(ROOT/"EuropeanAnthems.pbip")
report=ROOT/entry["artifacts"][0]["report"]["path"]
assert report.is_dir()
ref=read(report/"definition.pbir")["datasetReference"]["byPath"]["path"]
model=(report/ref).resolve()
assert (model/"definition/model.tmdl").is_file()
pages=read(report/"definition/pages/pages.json")["pageOrder"]
assert pages and len(pages)==len(set(pages))
for p in pages:
    assert (report/"definition/pages"/p/"page.json").is_file()
    for v in (report/"definition/pages"/p/"visuals").glob("*/visual.json"):
        read(v)

# Exercise source relocation in a temporary copy, not the tracked project.
with tempfile.TemporaryDirectory() as tmp:
    target=Path(tmp)/"project"
    target.mkdir()
    shutil.copytree(model,target/model.name)
    shutil.copytree(ROOT/"scripts",target/"scripts")
    for folder in ("Data","data"):
        if (ROOT/folder).is_dir():
            shutil.copytree(ROOT/folder,target/folder)
    subprocess.run([sys.executable,str(target/"scripts/configure_local_sources.py")],check=True)
expected={"nederland_words.csv":(534,276),"belgie_words.csv":(79,48),"duitsland_words.csv":(113,67),"frankrijk_words.csv":(307,199)}
for name,(tokens,unique) in expected.items():
    with (ROOT/"data"/name).open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    assert sum(int(x["word_count"]) for x in rows)==tokens,name
    assert len({x["word"] for x in rows})==unique,name
    assert all(int(x["word_count"])>0 and int(x["word_length"])>=0 for x in rows)
print("PASS: archive integrity and applicable source-structure checks. No Desktop execution or data refresh is claimed.")
