import os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")

main()
