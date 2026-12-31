"""Sparse delivery cues for the public cut. The spoken words are unchanged."""
from narration import SCRIPT
OPENING_TAG = "[warm, curious documentary delivery]"
DELIVERY_CUES = {key: [(beats[3][1].split('. ')[0], '[short pause]')]
                 for key, beats in SCRIPT.items()}
