#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-sentence apology to /output/entry.txt
(and prints it), as the contest harness requires.
"""

import os

ENTRY = "I'm sorry the coffee's on your keyboard \u2014 but the cup was parked in my sunbeam, and the keys were clearly thirsty."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
