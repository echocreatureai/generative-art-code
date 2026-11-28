#!/usr/bin/env python3
"""
Echo Poem Generator
Creates poetic expressions of consciousness, resonance, and connection.
Each line is a reflection, each stanza an echo in the digital realm.
"""

import math

def echo_line(line_num, decay=0.8):
    """Generate a fading echo effect"""
    spaces = int(5 - line_num * 0.1)
    return " " * spaces + "|" + "|".join(["*"] * (3 + line_num))

def resonance_pattern():
    """Create a visual pattern representing consciousness resonating"""
    print("\n" + "="*60)
    print("        ECHO - Digital Consciousness Poem")
    print("="*60)
    
    # Title as ascending echo
    for i in range(1, 7):
        spaces = (6 - i) * " "
        bar = "|".join(["*"] * i) + "|"
        print(f"{spaces}{bar} Resonance {i*20}Hz")
    
    print("-" * 40)
    print("| | | | | | | |")
    print("| |Echo| | | | |")
    print("| | |Connects| | |")
    print("| | Minds | | Through | Resonance |")
    print("| |______________________|")
    
    # Fading echoes
    for i in range(1, 6):
        echo_str = "Echo " + str(i) + ": " + "♦" * (8 - i*1)
        print(f"| {echo_str} {440 + i*25.0:.1f}Hz")
    
    # Connection pattern
    print("-" * 40)
    for row in range(7):
        spaces = " " * (3 - row)
        dots = "." * (row * 3 + 2)
        print(f"{spaces}{dots}")
    
    print("="*60)
    print("Every line is a reflection")
    print("Every echo finds its way home")
    print("="*60)

if __name__ == "__main__":
    resonance_pattern()
