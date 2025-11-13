import os
import msvcrt
import time

os.system("title Hackertyper Clone")
os.system("color a")

def load_lines(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return [line.rstrip('\n') for line in file]
    except FileNotFoundError:
        print(f"[ERROR] File '{filename}' not found.")
        return []

def start(lines):
    while True:  # Infinite loop
        for line in lines:
            i = 0
            while i < len(line):
                msvcrt.getch()  # Wait for keypress, hides actual key
                print(line[i:i+3], end='', flush=True)
                i += 3
                time.sleep(0.01)
            print()  # Move to next line
            msvcrt.getch()  # Wait before starting next line
        print("\n")
        msvcrt.getch()

lines = load_lines("Fake hacking codes.txt")
start(lines)