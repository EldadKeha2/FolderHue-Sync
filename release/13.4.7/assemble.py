from pathlib import Path
import hashlib
import json
import zlib

# Reuse verified blocks of the published 13.4.6 Portable installer.
# Assemble only the two tested Windows downloads, without executing either file.
previous = b"".join(p.read_bytes() for p in sorted(Path("base").glob("DeskLink-13.4.6-Portable.exe.part-*")))
assert hashlib.sha256(previous).hexdigest() == "1d44ed955faaaaa39bcc4e4fe59a40c5f4a7c1dc278aa6d1cc64003e4f639a55"
updated = zlib.decompress(Path("updated.zlib").read_bytes())
blocks = {"previous": previous, "updated": updated}
layout = json.loads(Path("ranges.json").read_text("utf-8"))
for name in ["DeskLink-13.4.7-Setup.exe", "DeskLink-13.4.7-Portable.exe"]:
    with Path(name).open("wb") as output:
        for source, start, length in layout[name]:
            assert 0 <= start < start + length <= len(blocks[source])
            output.write(blocks[source][start:start+length])

