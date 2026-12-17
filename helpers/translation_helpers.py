def uci_to_int(uci): # assuming 0 is a8 and 63 is h1
    col = uci[0]
    row = uci[1]

    return (ord(col) - ord("a")) + ((7 - (int(row) - 1)) * 8)

def int_to_uci(pos):
    col = chr(ord("a") + pos % 8)
    row = 8 - pos // 8

    return f"{col}{row}"