# Presentation Order Randomizer

A simple Python script to randomize group presentation order for classes.

## Usage

Run the script interactively:

```bash
python3 randomize_presentations.py
```

The script will:
1. Prompt you to enter group names (one per line)
2. Press Enter twice when done entering groups
3. Display the randomized presentation order
4. Optionally save the order to a timestamped text file

## Requirements

- Python 3.x (no additional packages needed)

## Example

```
=== Presentation Order Randomizer ===

Enter group names (one per line).
Press Enter twice when done.

Group 1: Team Alpha
Group 2: Team Beta
Group 3: Team Gamma
Group 4: Team Delta
Group 5:

Randomizing order for 4 groups...

==================================================
PRESENTATION ORDER
==================================================

1. Team Gamma
2. Team Alpha
3. Team Delta
4. Team Beta

==================================================

Save to file? (y/n): y

Order saved to: presentation_order_20250107_143022.txt

Done!
```
