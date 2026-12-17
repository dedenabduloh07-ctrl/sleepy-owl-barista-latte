"""Write the judged image to /output/entry.png (standard library only).

The artwork is drawn by draw.py and committed as art.png (1024x1024).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "art.png"), dest)


if __name__ == "__main__":
    main()
