def cs351Proj1():
    fname = input("Enter filename: ")
    print ("Original File name: ", fname)
    

    hcodename = determineHuffmanCode(fname)
    print ("Huffman Code File name: ", hcodename)
    
    encodedname = convertToHuffman(fname, hcodename)
    print ("Huffman Encoded File name: ", encodedname)
    
    decodedname = convertFromHuffman(encodedname, hcodename)
    print ("Final/Decoded File name: ", decodedname)
    
#call main function
cs351Proj1()