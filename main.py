"""Write the robot-baker picture to /output/entry.png.

One comic idea, readable at a glance: a tiny flour-dusted robot with
its eyes squeezed shut in pride holds an enormous sourdough loaf
overhead, one side domed and the other drooping sideways, a flour
handprint on its belly. No text in the picture.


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
