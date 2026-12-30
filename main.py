#!/usr/bin/env python3
"""Writes the bus's one-sentence excuse to /output/entry.txt."""
SENTENCE = ("I saw you waving, but my wing mirror's been loose since March, "
            "and I only trust what's directly ahead of me.")
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(SENTENCE)
