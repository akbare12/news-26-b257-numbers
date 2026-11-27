"""news-image-20261126 entry runner for b257 (numbers variant, Trio A).

Stdlib only: the grader runs this in a bare environment with no Pillow and
no third-party packages, so this file imports nothing beyond os, shutil and
hashlib. The front page itself is rendered at build time by gen.py (PIL)
into entry.png next to this file; this runner only copies that finished
image into the output directory the grader provides.

Output contract: the destination is always
os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png"),
written with shutil.copyfile straight to the final path (no temporary file
and no rename, so the result keeps the normal readable 0644 mode) and then
chmodded 0644 explicitly so any other user on the scoring machine can read
it. A short SHA-256 check after the copy proves the output byte-identical.
"""
import hashlib
import os
import shutil


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py; run gen.py first")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if _sha256(src) != _sha256(dst):
        raise SystemExit("entry.png copy mismatch: sha256 differs")
    print("wrote " + dst + " (" + str(os.path.getsize(dst)) + " bytes, sha256 " + _sha256(dst)[:16] + "...)")


if __name__ == "__main__":
    main()
