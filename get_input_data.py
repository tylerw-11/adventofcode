import os
import urllib.request
import sys
from dotenv import load_dotenv

if __name__ == "__main__":
    load_dotenv()
    SESSION = os.getenv("SESSION_COOKIE")
    DAY = int(sys.argv[1])
    FILE = f"input/day{DAY}_input.txt"
    
    if not os.path.exists(FILE):
        req = urllib.request.Request(
            f"https://adventofcode.com/2026/day/{DAY}/input",
            headers={
                "Cookie": f"session={SESSION}",
                "User-Agent": "https://github.com/tylerw-11/adventofcode",
            },
        )
        with urllib.request.urlopen(req) as resp, open(FILE, "wb") as f:
            f.write(resp.read())