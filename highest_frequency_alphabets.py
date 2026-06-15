import sys
from collections import Counter

def find_highest_freq_alphabets(lines):
    for i, line in enumerate(lines):
        # Filter to keep only uppercase and lowercase alphabetic characters
        alphabets = [ch for ch in line if ch.isalpha()]
        
        if not alphabets:
            print(f"Line {i+1}: No alphabets found")
            continue
            
        # Count frequencies
        counts = Counter(alphabets)
        max_freq = max(counts.values())
        
        # Get all characters that match the max sequence
        highest_chars = [ch for ch, freq in counts.items() if freq == max_freq]
        
        # Sort characters. Standard string sort handles Capital (A-Z) before Small (a-z) perfectly
        # since ASCII A-Z is 65-90 and a-z is 97-122
        highest_chars.sort()
        
        result = "".join(highest_chars)
        print(f"Line {i+1}: '{result}' (Frequency: {max_freq})")

if __name__ == "__main__":
    # Example input
    sample_lines = [
        "HelloWorld hH wW!!",
        "AaBbCc ddD",
        "abcabcABCABCzzZZ",
        "123!@#"
    ]
    
    print("Testing with sample lines:")
    find_highest_freq_alphabets(sample_lines)
