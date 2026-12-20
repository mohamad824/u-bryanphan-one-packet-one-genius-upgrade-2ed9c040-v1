import os

LINE = "Bloom the seasoning in hot sesame oil with garlic and chilli for 20 seconds, toss in the noodles, lime and a soft egg — smoky, glossy, restaurant-grade."


def main():
    assert "\n" not in LINE and len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
