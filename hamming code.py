def hamming74_encode(d1, d2, d3, d4):
    # build 7-bit array with 1-based indexing
    code = [None] * 8   # index 0 unused, bits at 1..7

    # place data bits
    code[3], code[5], code[6], code[7] = d1, d2, d3, d4

    # parity bits (even parity)
    code[1] = (code[3] + code[5] + code[7]) % 2   # P1 checks 1,3,5,7
    code[2] = (code[3] + code[6] + code[7]) % 2   # P2 checks 2,3,6,7
    code[4] = (code[5] + code[6] + code[7]) % 2   # P4 checks 4,5,6,7

    return code[1:]   # return positions 1..7


def hamming74_decode(received):
    # make 1-based
    r = [None] + received

    # syndrome bits
    s1 = (r[1] + r[3] + r[5] + r[7]) % 2
    s2 = (r[2] + r[3] + r[6] + r[7]) % 2
    s4 = (r[4] + r[5] + r[6] + r[7]) % 2

    # error position = binary (s4 s2 s1)
    error_pos = s4 * 4 + s2 * 2 + s1 * 1

    if error_pos != 0:
        print(f"Error detected at position {error_pos}")
        r[error_pos] ^= 1   # flip the bit
    else:
        print("No error detected")

    corrected = r[1:]   # drop index 0
    return corrected


# -------- MAIN --------
# Input 4 bits as a string
data_str = input("Enter 4 data bits (e.g. 1011): ")
d1, d2, d3, d4 = map(int, data_str)

# Encode
encoded = hamming74_encode(d1, d2, d3, d4)
print("Encoded 7-bit Hamming code:", encoded)

# Input received code as string
recv_str = input("Enter received 7 bits (e.g. 1011011): ")
received = list(map(int, recv_str))

# Correct errors
corrected = hamming74_decode(received)
print("Corrected code:", corrected)

# Extract data bits (positions 3,5,6,7)
data = [corrected[2], corrected[4], corrected[5], corrected[6]]
print("Decoded data bits:", data)
