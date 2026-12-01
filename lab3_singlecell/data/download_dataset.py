"""Prepare the Lab 3 dataset in this directory."""
from pathlib import Path
import shutil
import urllib.request

URL = "https://datasets.cellxgene.cziscience.com/8d7fad46-2f37-4aa0-ac9d-babbc36efb6f.h5ad"
SIZE = 217094236
DEST = Path(__file__).with_name("su2020_pbmc_covid.h5ad")
SHARED = Path("/fs/ess/PNS0503/BIOLOGICAL_DISCOVERY_DAYTON/materials/bio462_complabs/lab3_singlecell/data/su2020_pbmc_covid.h5ad")


def ensure_dataset():
    if DEST.exists():
        if DEST.stat().st_size != SIZE:
            raise RuntimeError(f"{DEST} has an unexpected size. Ask your instructor for help; it was not overwritten.")
        print(f"Dataset is ready: {DEST}")
        return DEST

    partial = DEST.with_suffix(".h5ad.part")
    if SHARED.is_file() and SHARED.stat().st_size == SIZE:
        print("Copying the dataset from OSC project storage to your data folder...")
        shutil.copyfile(SHARED, partial)
    else:
        print("Shared copy unavailable. Downloading 217 MB; this may take a few minutes...")

        def progress(blocks, block_size, total):
            if total > 0:
                print(f"\rDownloaded {min(blocks * block_size * 100 // total, 100)}%", end="", flush=True)

        urllib.request.urlretrieve(URL, partial, reporthook=progress)
        print()
    if partial.stat().st_size != SIZE:
        raise RuntimeError(f"Transfer incomplete; partial file retained at {partial}. Run this cell again to retry.")
    partial.replace(DEST)
    print(f"Dataset is ready: {DEST}")
    return DEST


if __name__ == "__main__":
    ensure_dataset()
