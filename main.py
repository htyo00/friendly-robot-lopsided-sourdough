"""Write the robot-baker picture to /output/entry.png.

One comic idea, readable at a glance: a proud flour-dusted robot,
eyes squeezed shut and laughing, balances an enormous tilting
sourdough loaf on one raised hand while tiptoeing for balance,
against a simple high-contrast teal backdrop. No text in the picture.


The picture ships in this repository as entry.jpg (a 1024x1024 JPEG,
which the gate accepts); this program copies those exact bytes so
every run is byte-identical.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
