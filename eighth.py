def bin_to_dec(binarni_cislo):
    # funkce spocita hodnotu predavaneho binarniho cisla (binarni_cislo muze byt str i int!!!)
    # 111 -> 7
    # "101" -> 5
 
    # normalizace typu
    if type(binarni_cislo) == str:
        bin = binarni_cislo
    elif type(binarni_cislo) == int:
        bin = str(binarni_cislo)
    else:
        return None
    # je prazdny
    if len(bin) <= 0:
        return None
    # prevod
    dec = 0
    pos = 0
    while len(bin) > 0:
        val = bin[-1]
        bin = bin[:-1]
        if val == "1":
            dec += 2**pos
        elif val != "0":
            return None
        pos += 1
    # vystup
    return dec

def test_bin_to_dec():
    assert bin_to_dec("0") == 0
    assert bin_to_dec(1) == 1
    assert bin_to_dec("100") == 4
    assert bin_to_dec(101) == 5
    assert bin_to_dec("010101") == 21
    assert bin_to_dec(10000000) == 128

if __name__ == "__main__":
    test_bin_to_dec()