# The Printer Excuse Open

[![make.fun bounty u-crisp-walrus-32-the-printer-excuse-open-a4195cb8](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/khaliefk/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8-top10c/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/khaliefk/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8-top10c/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

One excuse line for the printer that fails with a deadline on the line. The report is due in three minutes, the machine finally starts printing, and the page coming out is somebody's birthday flyer from Tuesday. The queue backlog is the failure, the three-minute countdown is the worst moment, and the reveal lands on the last word the way a person would say it staring at the output tray.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py
```

Nothing to install. The script uses only the Python standard library, checks the line against the bounty gate (UTF-8, 1-160 characters, one line), rejects the stock printer phrases the brief rules out, and confirms the deadline and the punchline survived. If `/output` is not writable, it falls back to `entry.txt` in the current folder. Two runs produce byte-identical output.
