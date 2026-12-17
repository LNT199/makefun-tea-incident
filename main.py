import os

ENTRY = "Please forgive me: I deleted the production database. I've made tea for the on-call, signed the incident report myself, and I'll retype every customer's name from memory — starting with yours."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
