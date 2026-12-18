"""Restore the large files from a downloaded copy of the repository."""
import argparse
import urllib.request, hashlib, json, os, shutil, tempfile
from pathlib import Path
root = Path(__file__).resolve().parent
def local(name):
    path = (root / name).resolve()
    path.relative_to(root)
    return path
def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for data in iter(lambda: stream.read(1048576), b""):
            h.update(data)
    return h.hexdigest()
def main():
    entries = (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    hashes = {line[66:]: line[:64] for line in entries}
    parts = json.loads((root / "parts.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--lcf", action="store_true", help="Restore and verify only the LCF directory")
    group.add_argument("--fieldwork", action="store_true", help="Restore and verify only Fieldwork")
    group.add_argument("--orchard", action="store_true", help="Restore and verify only Fieldwork/Orchard")
    opts = parser.parse_args()
    if opts.orchard:
        hashes = {k:v for k,v in hashes.items() if k.startswith("Fieldwork/Orchard/")}
        parts = {k:v for k,v in parts.items() if k.startswith("Fieldwork/Orchard/")}
    elif opts.fieldwork:
        hashes = {k:v for k,v in hashes.items() if k.startswith("Fieldwork/")}
        parts = {k:v for k,v in parts.items() if k.startswith("Fieldwork/")}
    elif opts.lcf:
        hashes = {k:v for k,v in hashes.items() if k.startswith("LCF/")}
        parts = {k:v for k,v in parts.items() if k.startswith("LCF/")}
    for name, files in parts.items():
        target = local(name)
        if target.exists():
            if digest(target) != hashes[name]:
                raise SystemExit("Existing file differs, left untouched: " + name)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=target.parent,delete=False) as tmp:
            temp = Path(tmp.name)
        try:
            with temp.open("wb") as output:
                if not files and name == "Aerials/Original TIFFs/24.tif":
                    with urllib.request.urlopen("https://mil.library.ucsb.edu/ap_images/eag-18/eag-18_1634.tif",timeout=180) as scan:
                        shutil.copyfileobj(scan,output)
                for part in files:
                    with local(part).open("rb") as stream:
                        shutil.copyfileobj(stream,output)
            if digest(temp) != hashes[name]:
                raise SystemExit("Checksum mismatch: " + name)
            os.replace(temp,target)
            print("Restored",name)
        finally:
            if temp.exists(): temp.unlink()
    failed = [name for name, expected in hashes.items() if not local(name).is_file() or digest(local(name)) != expected]
    if failed: raise SystemExit("Check these files: " + ", ".join(failed))
    print("Verified",len(hashes),"files.")
if __name__ == "__main__": main()
