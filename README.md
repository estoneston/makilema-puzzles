# makilema-puzzles

Public image hosting for the Makilema (@makilema_00) Swahili football puzzles posted through Buffer.

- `images/` holds one PNG per post: `YYYY-MM-DD-am.png` (6:30 EAT) and `YYYY-MM-DD-pm.png` (19:00 EAT).
- `tools/make_puzzle.py CONFIG.json OUT.png` renders a 1080x1350 "MIMI NI NANI?" puzzle with 4 players. Colours are the club colours (circle background, shirt) of the club where they played with the answer. See `tools/example.json`.
- Fonts in `tools/fonts/` are Anton and Oswald (SIL Open Font License).
