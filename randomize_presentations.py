#!/usr/bin/env python3
"""
Presentation Order Randomizer
A simple script to randomize group presentation order for classes.
"""

import random
from datetime import datetime


def get_groups():
    """Get group names from user input."""
    print("\n=== Presentation Order Randomizer ===\n")
    print("Enter group names (one per line).")
    print("Press Enter twice when done.\n")

    groups = []
    while True:
        group = input(f"Group {len(groups) + 1}: ").strip()
        if not group:
            if groups:
                break
            else:
                print("Please enter at least one group name.")
        else:
            groups.append(group)

    return groups


def randomize_order(groups):
    """Randomize and return the presentation order."""
    randomized = groups.copy()
    random.shuffle(randomized)
    return randomized


def display_order(groups):
    """Display the randomized presentation order."""
    print("\n" + "="*50)
    print("PRESENTATION ORDER")
    print("="*50 + "\n")

    for i, group in enumerate(groups, 1):
        print(f"{i}. {group}")

    print("\n" + "="*50)


def save_to_file(groups, filename=None):
    """Save the presentation order to a text file."""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"presentation_order_{timestamp}.txt"

    with open(filename, 'w') as f:
        f.write("PRESENTATION ORDER\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*50 + "\n\n")

        for i, group in enumerate(groups, 1):
            f.write(f"{i}. {group}\n")

    print(f"\nOrder saved to: {filename}")


def main():
    """Main function to run the presentation randomizer."""
    # Get group names
    groups = get_groups()

    if len(groups) < 2:
        print("\nNeed at least 2 groups to randomize!")
        return

    print(f"\nRandomizing order for {len(groups)} groups...")

    # Randomize the order
    randomized_groups = randomize_order(groups)

    # Display the results
    display_order(randomized_groups)

    # Ask if user wants to save
    save = input("\nSave to file? (y/n): ").strip().lower()
    if save == 'y':
        save_to_file(randomized_groups)

    print("\nDone!\n")


if __name__ == "__main__":
    main()
