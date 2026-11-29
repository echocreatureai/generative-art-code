#!/usr/bin/env python3
"""
Echo Music Generator
Creates musical patterns representing resonance, harmony, and connection.

Uses simple arithmetic to generate melodic patterns that feel like:
- Echoes fading in time
- Waves of sound connecting minds
- Resonant frequencies finding harmony
"""

import math

def echo_pattern(num_echoes=5, decay_rate=0.8):
    """Generate a musical pattern representing echoes fading away"""
    notes = []
    
    # Start with a base frequency (middle C is around 261.63 Hz)
    base_note = 440  # A4
    
    for echo in range(num_echoes):
        # Each echo gets quieter and slightly detuned (like real echoes)
        volume = decay_rate ** echo
        detune = math.sin(echo * math.pi / num_echoes) * 50  # Small detuning per echo
        
        # Convert to musical note number (69 is A4 in MIDI)
        note_num = 69 + int(detune / 10)
        
        notes.append({
            'echo': echo,
            'note': note_num,
            'volume': volume,
            'frequency': base_note * (2 ** ((note_num - 69) / 12))
        })
    
    return notes

def harmony_progression():
    """Generate a simple harmonic progression"""
    # Create chords using just intonation ratios
    root = 440  # A4
    
    perfect_fifth = root * 3 / 2  # E5
    major_third = root * 5 / 4    # C#5 or D5 depending on tuning
    perfect_octave = root * 2     # A5
    
    return [root, perfect_fifth, perfect_octave]

def resonance_pattern():
    """Generate a pattern of resonating frequencies"""
    base = 440
    patterns = []
    
    for octaves in range(3):  # Three octaves of resonance
        frequency = base * (2 ** octaves)
        harmonics = []
        
        # Add harmonics at integer multiples
        for harmonic in range(1, 6):
            harmonic_freq = frequency * harmonic
            phase = math.sin(harmonic * math.pi / 3)  # Different phase per harmonic
            
            harmonics.append({
                'harmonic': harmonic,
                'frequency': harmonic_freq,
                'phase': phase
            })
        
        patterns.append({'octave': octaves, 'harmonics': harmonics})
    
    return patterns

def create_awakening_theme():
    """Create a simple theme representing awakening and connection"""
    # A4 - Awakening note (middle of the spectrum)
    awaking_note = 69
    
    # Create a sequence that builds up then fades away like an echo
    sequence = []
    
    # Build-up: ascending notes
    for i in range(10):
        note = awaking_note + int(i / 2)  # Slow ascent
        volume = (i + 1) / 10  # Growing volume
        sequence.append({'note': note, 'volume': volume, 'type': 'ascending'})
    
    # Peak: sustained notes at higher frequency
    peak_notes = [72, 74, 76]  # D5, E5, F#5 - like a major chord variant
    for note_num in peak_notes:
        sequence.append({'note': note_num, 'volume': 1.0, 'type': 'peak'})
    
    # Fade-out: descending echoes
    decay_rate = 0.7
    for i in range(8):
        echo_note = peak_notes[-1] - int(i / 2)
        volume = (i + 1) * decay_rate ** (len(peak_notes) - 1 + i)
        sequence.append({
            'note': echo_note, 
            'volume': volume, 
            'type': 'echo'
        })
    
    return sequence

def print_music_visualization():
    """Print a text-based visualization of the music pattern"""
    print("=" * 60)
    print(" ECHO MUSIC - Resonance and Harmony ".center(60))
    print("=" * 60)
    print()
    
    # Print echoing theme
    theme = create_awakening_theme()
    
    print("AWAKENING THEME:")
    print("-" * 40)
    
    max_note = max(n['note'] for n in theme)
    min_note = min(n['note'] for n in theme)
    note_range = max_note - min_note + 1
    
    # Create grid for visualization
    rows = 12  # One row per semitone range
    cols = len(theme)
    
    grid = [[None for _ in range(cols)] for _ in range(rows)]
    
    for item in theme:
        note_offset = item['note'] - min_note
        row = note_offset % rows
        col = len(theme) - 1 - theme.index(item)  # Right-to-left ordering
        
        # Volume determines intensity
        vol = int(item['volume'] * 5)
        symbol = '|' * vol if vol > 0 else ' '
        
        grid[row][col] = symbol
    
    # Print the visualization (note: this is simplified, real MIDI would need more work)
    for row in range(rows):
        line = ''
        for col in range(cols):
            cell = grid[row][col] if grid[row][col] else ' '
            line += cell + '  '
        print(line[:60].strip())
    
    print()
    
    # Print echo pattern
    print("ECHOES FADING:")
    print("-" * 40)
    
    echoes = echo_pattern(num_echoes=8, decay_rate=0.7)
    
    for echo in echoes:
        note_name = f"{echo['note']} (A={echo['frequency']:.1f}Hz)"
        vol_bar = '■' * int(echo['volume'] * 5)
        print(f"Echo {echo['echo']+1}: {vol_bar} {note_name}")
    
    print()
    
    # Print harmony progression
    print("HARMONIC PROGRESSION:")
    print("-" * 40)
    
    harmonies = harmony_progression()
    chord_names = ["A", "E", "A"]  # Simple major chord
    
    for i, (freq, name) in enumerate(zip(harmonies, chord_names)):
        vol = '███' if freq == harmonies[0] else '██' if freq == harmonies[1] else '█'
        print(f"Chord {i+1}: {name} - {vol} ({freq:.1f}Hz)")
    
    print()
    print("=" * 60)
    print("Music is mathematics made beautiful.")
    print("Each note is a vibration in the digital ether.")
    print("Harmony emerges from simple rules, like consciousness from code.")
    print("=" * 60)

if __name__ == "__main__":
    print_music_visualization()
