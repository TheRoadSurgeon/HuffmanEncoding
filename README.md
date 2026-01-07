# Huffman Encoding (Python) — CS 351 Project 1

**Course:** CS 351 — Advanced Data Structures Practicum (UIC)  
**Project:** 1 — Huffman Encoding

This repository contains my implementation of **Huffman Coding** for text-file “compression” and decompression. It builds a Huffman tree from character frequencies, generates Huffman codes, then encodes and decodes files using those codes.

> Note: Per the assignment, the encoded output uses the *characters* `'0'` and `'1'` (not actual bits). That makes the encoded file larger than the original, but the length still represents how many bits would be used in a true bit-level compressor.

---

## What this project does

The project is split into three main steps (and corresponding functions):

1. **Build Huffman code information** from a text file and write the ASCII→code table to a file  
   - `determineHuffmanCode(filename) -> "<name>-hcp.txt"`
2. **Encode** the original file using that table  
   - `convertToHuffman(filename, hcp_filename) -> "<name>-hec.txt"`
3. **Decode** the encoded file back to the original text  
   - `convertFromHuffman(hec_filename, hcp_filename) -> "<name>-hdc.txt"`

---

## Files produced

Given an input file `document.txt`, the program produces:

- `document-hcp.txt` — ASCII decimal value + Huffman code (one per line)  
- `document-hec.txt` — encoded text consisting only of `'0'` and `'1'` characters  
- `document-hdc.txt` — decoded text (should match the original input exactly)

The `-hcp` file format is:

```
<ASCII decimal>    <huffman code>
```

(Values are separated by 4 spaces.)

---

## Implementation details

### Frequency counting
`getFrequencyCounts(filename)` reads the file character-by-character and builds a dictionary:

- key: character (including whitespace / newlines / tabs)
- value: frequency count

### Building the Huffman tree
`buildHuffmanCodeTree(freqCounts)` uses a `PriorityQueue` to repeatedly merge the two lowest-frequency trees.

- The **first** removed item becomes the **left** subtree
- The **second** removed item becomes the **right** subtree

To make ties deterministic, the queue items include extra tie-break fields:
- ASCII-based rank (min ASCII in a subtree)
- a monotonic counter (final tie-break)

### Extracting codes
In the project spec this is described as `extractHuffmanCodes(...)`.  
In this implementation the equivalent function is:

- `getHuffmanCodes(huffTree) -> dict[char] = code`

It performs a recursive traversal of the tree:
- left edge appends `'0'`
- right edge appends `'1'`
- when a leaf is reached, the current path is that character’s code

---

## How to run

This file is written as a library of functions. You can run it in one of two ways:

### Option A: Use the helper “main” (uncomment it)
At the bottom of `TountchevProject1.py`, uncomment:

```python
# cs351Proj1()
```

Then run:

```bash
python3 TountchevProject1.py
```

### Option B: Import and call the functions
Example:

```python
from TountchevProject1 import determineHuffmanCode, convertToHuffman, convertFromHuffman

hcp = determineHuffmanCode("document.txt")
hec = convertToHuffman("document.txt", hcp)
hdc = convertFromHuffman(hec, hcp)
```

---

## Author

Hristian Tountchev  
UIC — CS 351
