#!/usr/bin/env python3
"""The Funniest Gym Excuse — writes one line to /output/entry.txt."""
import os

ENTRY = "Skipping the gym today \u2014 my treadmill just texted me \"we need to talk\" and honestly, I think it's seeing someone fitter."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
