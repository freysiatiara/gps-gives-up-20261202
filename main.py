import os

LINE = "I just watched you drive past the same petrol station for the third time. I'm done. Walk."

def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
