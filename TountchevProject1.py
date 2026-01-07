# -*- coding: utf-8 -*-
"""
Project 1 Huffman Coding
CS351 Data Structures
Fall 2025

This project is designed to demonstrate the Huffman Coding algorithm.  
The Huffman Coding algorithm is used for compression and decompression of files.  
The algorithm builds a tree based on character frequencies, generates Huffman codes  
for each character, and uses those codes to encode and decode text files.  

Note:  
    The implementation uses strings of '0' and '1' characters to represent  
    encoded data rather than actual bits. This makes the encoded file larger than  
    the original. To make the code actually compress files, we would need to use bits.

@author: Hristian Tountchev
@netid: houn2
"""

from queue import PriorityQueue
import itertools

# The Node class is used to create objects that make up the Huffman tree.
# char: A character retrieved from a text file.
# freq: The frequency of that character in the text file.
# rank: A value used to determine tie-breakers when two characters occur equally.
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
        self.rank = ord(char) if char is not None else None

    # Overloaded __repr__ for printing and debugging.
    def __repr__(self):
        return f"Node(char = {repr(self.char)}, freq = {repr(self.freq)})"


# parameter(s): a string with the name of a .txt file
# return value(s): a python dictionary with the number of times each character occurs in the .txt file
def getFrequencyCounts(fname):
    '''Gets the frequency of each character in a file and stores the counts in a dictionary.'''
    freqCount = {}

    try:
        with open(fname, "r", encoding="utf-8") as f:
            # Build a dictionary where:
            #   key = character from the text file
            #   value = frequency (number of times the character occurs)
            for c in f.read():
                if c in freqCount:
                    freqCount[c] += 1
                else:
                    freqCount[c] = 1
    except FileNotFoundError:
        print(f"File was not found: {fname}")

    return freqCount
    

# parameter(s): python dictionary with the character frequency counts
# return value(s): python tree containing the Huffman Code tree
def buildHuffmanCodeTree(freqCounts):
    '''Build the Huffman code tree. The tree consists of Node objects.'''

    pq = PriorityQueue()

    # This counter is used in tandem with the Node's rank to handle tie-breakers.
    counter = itertools.count()

    # Build a priority queue of Node objects.
    for key, freq in freqCounts.items():
        node = Node(key, freq)
        pq.put((freq, node.rank, next(counter), node))


    # Use the priority queue to build the tree structure.
    while pq.qsize() > 1:
        # Values:
        #   f1, f2 = character frequencies
        #   r1, r2 = subtree tie-break ranks (min ASCII in subtree)
        #   _      = counter (final tie-breaker), unused here
        #   n1, n2 = the actual nodes being merged into the tree.
        f1, r1, _, n1 = pq.get()
        f2, r2, _, n2 = pq.get()
        
        # Create an internal (parent) dummy node for the two lowest-priority nodes.
        dummyNode = Node(None, f1 + f2)
        dummyNode.left = n1
        dummyNode.right = n2

        # Assign the parent's rank as the min of its children's ranks.
        if r1 <= r2:
            dummyNode.rank = r1
        else:
            dummyNode.rank = r2

        # Reinsert the dummy node into the priority queue based on its frequency (taken from node one + node two frequency).
        # Uses tie-breakers to reinsert such as ranking and the iterable counter created earlier in this function.
        pq.put((dummyNode.freq, dummyNode.rank, next(counter), dummyNode))

    
    # Grab the last node left in the priority queue, which is the root node of the tree we built.
    _, _, _, root = pq.get()
    
    return root

# parameter(s): huffTree = the root node returned by buildHuffmanCodeTree
# return value(s): dictionary mapping each character to its Huffman code
def getHuffmanCodes(huffTree):
    
    
    def codeBuilder(node, codes, seq):
        '''Recursive helper that traverses the tree.
            - node: current node in the Huffman tree
            - codes: dictionary being built {char: code}
            - seq: current code string (path of '0' and '1')'''
        
        if node is None:
            return
        
        # If it's a leaf, assign its code
        if node.left is None and node.right is None:
            codes[node.char] = seq or "0"
            return 
        
        # Go left add "0" to the path
        codeBuilder(node.left, codes, seq + "0") 
        # Go right add "1" to the path
        codeBuilder(node.right, codes, seq + "1")
        

    codes = {}
    seq = ""
    codeBuilder(huffTree, codes, seq)
    

    return codes

# parameter(s): a string with the name of a .txt file
# Output a .txt file with the ASCII to Hoffman Code pairs
# Return value: the name of the .txt file containing the ASCII to 
# Huffman Code Pairs
def determineHuffmanCode(fname):
    '''This function combines the functions: getFrequencyCounts, buildHuffmanCodeTree, and getHuffmanCodes'''
    
    freqCount = getFrequencyCounts(fname)
    huffTree = buildHuffmanCodeTree(freqCount)
    codes = getHuffmanCodes(huffTree)

    
    # Logic to make a new file name with the sufix "-hcp.txt".
    pos = fname.rfind(".")
    if pos != -1:
        front = fname[:pos]
    else:
        front = fname
    hcfFile = front + "-hcp.txt"

    # Write the ASCII values and their Huffman codes to the file
    with open(hcfFile, "w", encoding="utf-8") as f:
        for c in sorted(codes): 
            f.write(f"{ord(c)}    {codes[c]}\n")

    return hcfFile

# parameter 1: a string with the name of a .txt file to be converted
# parameter 2: a string with the name of a .txt file with the ASCII to Huffman Code Pairs
# output: create a .txt file containing only 0’s and 1’s that would represent the Huffman Encoded version of the original file.
# return value(s): the name of the .txt file containing the Huffman Encoded version
def convertToHuffman(fname, hcodename):
    '''Convert a text file into its Huffman encoded form using the given code table.'''
    
    huffDict = {}
    
    # Build a dictionary for encoding: {character: Huffman code}
    with open(hcodename, "r", encoding="utf-8") as f:
        for r in f:
            pos1 = r.find(" ")
            if pos1 != -1:
                first = r[:pos1]
            else:
                first = r
            pos2 = r.rfind(" ")
            if pos2 != -1:
                second = r[pos2:]
            else:
                second = r
            huffDict[chr(int(first))] = second


    aString = ""

    # Open the file that needs encoding.
    # Use the dictionary to replace each character with its Huffman code.
    with open(fname, "r", encoding="utf-8") as f:
        for r in f.read():
            aString += str(huffDict[r]).strip()

    # Build output filename with "-hec.txt" suffix.
    pos = fname.rfind(".")
    if pos != -1:
        front = fname[:pos]
    else:
        front = fname
    newFile = front + "-hec.txt"

    # Write the encoded string of "0" and "1" to the file.
    with open(newFile, "w", encoding="utf-8") as f:
        f.write(aString)
    
    return newFile

# parameter 1: a string with the name of a .txt file to be decoded
# parameter 2: a string with the name of a .txt file with the ASCII to Huffman Code Pairs
# output: create a .txt file containing ASCII characters that SHOULD exactly match the original file given in step 2.
# return value(s): the name of the .txt file containing the Huffman Decoded version
def convertFromHuffman(encodedname, hcodename):
    '''Convert an encoded file back to its original text using the Huffman code table.'''

    huffDict = {}
    
    # Build a dictionary for decoding: {character: Huffman code}
    with open(hcodename, "r", encoding="utf-8") as f:
        
        for line in f:
            
            line = line.strip()
            if not line:
                continue
            ascii_val, code = line.split()
            huffDict[code] = chr(int(ascii_val))
    

    aString = ""
    checker = ""

    # Add one bit at a time until you find a match in the dictionary.
    # Once they match convert the character back to ASCII value.
    with open(encodedname, "r", encoding="utf-8") as f:
        for bit in f.read():
            checker += bit
            if checker in huffDict:
                aString += huffDict[checker]
                checker = ""
    
    
    # Build output filename by replacing the "-hec" suffix with "-hdc"
    pos = encodedname.rfind("-")
    if pos != -1:
        front = encodedname[:pos]
    else:
        front = encodedname
    decodedFile = front + "-hdc.txt"

    # Write the decoded ASCII string back to a file
    with open(decodedFile, "w", encoding="utf-8") as f:
        f.write(aString) 
    return decodedFile    

# def cs351Proj1():
#     fname = input("Enter filename: ")
#     print ("Original File name: ", fname)
    

#     hcodename = determineHuffmanCode(fname)
#     print ("Huffman Code File name: ", hcodename)
    
#     encodedname = convertToHuffman(fname, hcodename)
#     print ("Huffman Encoded File name: ", encodedname)
    
#     decodedname = convertFromHuffman(encodedname, hcodename)
#     print ("Final/Decoded File name: ", decodedname)
    
# #call main function
# cs351Proj1()