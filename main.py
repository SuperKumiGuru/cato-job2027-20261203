# Entry: an on-call SRE roast for 2027 - AI breaks prod, writes the postmortem, and the human signs it "blameless".
import os

ENTRY = 'By 2027 AI causes the outage and writes the postmortem; on-call means getting paged at 3 a.m. to sign it "blameless."'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
