"""One-line excuse a router gives when Wi-Fi drops at 99%."""
import os
os.makedirs("/output", exist_ok=True)
line = "Per my records the download reached 99%, which legally counts as 'basically done,' so I have closed your file and gone to lunch."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
