#!/usr/bin/env python3
"""Public-text scan for this site. Run before every publish; the pre-push hook runs it on every pushed file.

    python3 tools/site_scan.py FILE [FILE ...]

It reads each file whole, page scripts and styles included, because a calculator's code is published too. It FAILS
(exit 1) on anything that does not belong on a public page:
  internal-id    internal work ids (two-to-four-letter tags with a number, e.g. ABC-123) and ledger, dispatch or
                 ruling numbers
  internal-name  internal lane and code names
  private-repo   names of private repositories (this site's own repo name is allowed)
  local-path     local paths: /home/, ~/, a Windows user folder, WSL, file://, the private data folder
  local-address  localhost, loopback addresses and port numbers
  memory-address hex addresses and offsets (0x…, image+0x…)
  email          email addresses
  secret         token and key formats, and labelled credentials (the value is never printed)
Exit 0 when clean. A hit prints file:line:check plus the match (secrets print the check only).
"""
import re, sys

FAIL = [
    ("internal-id", re.compile(r"\b(?:MOD|FP|GC|SC|HME|BHE|WS|EEI|FE|PG|KM|EPV|CH2|AW|OP|PK-M|GL-R|DS-R|SR-R|ESD|ILR)-\d+[a-z]?\b")),
    ("internal-id", re.compile(r"\b(?:ledger (?:row|v)\s?\d|dispatch (?:id|no\.?)\s?\d|mike_\d+|v0\.\d{3}\b)", re.I)),
    ("internal-name", re.compile(r"\b(?:EEI|HME|BHH|BHE|KM lane|ruling channel|Modeling lane|World-Sim|WorldSim|Harvester|harvest(?:er)? lane|Game Companion lane|GC lane|PG lane|pk_outbox|kb/\d)\b", re.I)),
    ("internal-name", re.compile(r"\bBig ?Head\b", re.I)),
    ("private-repo", re.compile(r"\b(?:pivot-pipeline-core|pivot-save-companion|pivot-game-companion|pivot-prospect-generator|prospect-generator|ehm-knowledge|bhh-port|bhh-editor|ep2ehm-share)\b", re.I)),
    ("local-path", re.compile(r"/home/|(?<![\w.])~/|[A-Za-z]:\\Users|\\\\wsl|file://|EHMReRatesData|km_mirrors|km_public", re.I)),
    ("local-address", re.compile(r"\blocalhost\b|\b127\.0\.0\.\d+\b|\b0\.0\.0\.0\b|\bport\s+\d{2,5}\b|\b\d{1,3}(?:\.\d{1,3}){3}:\d{2,5}\b", re.I)),
    ("memory-address", re.compile(r"\b0x[0-9A-Fa-f]{2,}\b|image\+0x|\+0x[0-9A-Fa-f]+")),
    ("email", re.compile(r"\b[\w.+-]+@[\w-]+\.(?:com|net|org|io|dev|co|uk|ca|de|fr|se|fi|ru|edu)\b", re.I)),
]
SECRETS = [
    re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"\bAIza[0-9A-Za-z\-_]{35}"),
    re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_\-]{32,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)\b(?:api[_-]?key|client[_-]?key|secret[_-]?key|access[_-]?token|auth[_-]?token|password)\b[\"']?\s*[:=]\s*[\"'][A-Za-z0-9/+_\-]{12,}[\"']"),
    re.compile(r"(?i)[?&](?:key|api_key|apikey|client_key|token)=[A-Za-z0-9]{12,}"),
    re.compile(r"(?i)(?<![A-Za-z0-9_])key\s*[=:]\s*[`\"']?[0-9a-f]{16,}(?![0-9a-z])"),
]

def scan(path, text):
    hits = []
    for n, line in enumerate(text.split("\n"), 1):
        for name, rx in FAIL:
            for m in rx.finditer(line):
                hits.append(f"FAIL {path}:{n}:{name} {m.group(0)!r}")
        for rx in SECRETS:
            if rx.search(line):
                hits.append(f"FAIL {path}:{n}:secret")
    return hits

def main(files):
    allhits = []
    for f in files:
        try:
            text = open(f, encoding="utf-8").read()
        except (UnicodeDecodeError, IsADirectoryError):
            continue
        allhits += scan(f, text)
    for h in allhits:
        print(h)
    print(f"site_scan: {len(files)} file(s), {len(allhits)} FAIL")
    return 1 if allhits else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
