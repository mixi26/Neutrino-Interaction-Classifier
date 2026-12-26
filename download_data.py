"""Download the simulated event files used by the notebook (42 files, about 75 MB)."""
import urllib.request
from pathlib import Path

URL = "http://www.hep.ucl.ac.uk/undergrad/0056/other/projects/nova/neutrino{}.h5"
FILES = [*range(1, 25), *range(300, 306), *range(350, 362)]

folder = Path("data/nova")
folder.mkdir(parents=True, exist_ok=True)
for i in FILES:
    target = folder / f"neutrino{i}.h5"
    if not target.exists():
        print("downloading", target.name)
        partial = target.with_suffix(".part")
        urllib.request.urlretrieve(URL.format(i), partial)
        partial.rename(target)
print("done:", folder)
