#!/usr/bin/env python3
"""Generate main.py: the bounty entry program.

Embeds entry.png as base64 so the program is self-contained:
it writes the exact image bytes to /output/entry.png with no network
and no dependency on any other file in the repo.
"""
import base64
import textwrap

with open("entry.png", "rb") as f:
    raw = f.read()

b64 = base64.b64encode(raw).decode("ascii")
wrapped = "\n".join(textwrap.wrap(b64, 100))

header = '''#!/usr/bin/env python3
"""make.fun bounty entry: Sum up 28 November's world news in one image.

Writes the pre-rendered news-summary image (1024x1024 PNG, drawn
procedurally — see compose.py) to /output/entry.png.

No network access. Deterministic: the embedded bytes are fixed, so
every run writes the identical file.
"""

import base64
import os

IMAGE_B64 = (
'''

footer = '''
)


def main():
    os.makedirs("/output", exist_ok=True)
    data = base64.b64decode(IMAGE_B64)
    with open("/output/entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
'''

lines = [f'    "{line}"' for line in wrapped.split("\n")]
with open("main.py", "w") as f:
    f.write(header)
    f.write("\n".join(lines))
    f.write(footer)

print("wrote main.py, embedded bytes:", len(raw))
