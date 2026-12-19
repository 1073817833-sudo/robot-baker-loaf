"""One Image entry: a friendly robot trying to bake bread.

The picture (robot-baker.jpg, 1024x1024) shows a tiny, earnest kitchen
robot dusted in flour, proudly holding up a hilariously lopsided
sourdough loaf. One clear comic idea, instantly readable: the little
baker is thrilled; the loaf is not cooperating.

This program copies the picture to entry.png under /output
(or $MAKEFUN_OUTPUT_DIR). The gate accepts a whole PNG or JPEG of
1024 by 1024 pixels, at most 1 MiB.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "robot-baker.jpg")


def main():
    size = os.path.getsize(SOURCE)
    if size > 1048576:
        raise ValueError("image must be at most 1 MiB")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    os.chmod(target, 0o644)
    print("wrote", target, f"({size} bytes)")


if __name__ == "__main__":
    main()
