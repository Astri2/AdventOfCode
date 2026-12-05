def merge_codes(code1, code2):
    res = list(code1)
    for i, (c1, c2) in enumerate(zip(code1, code2)):
        if c2 == '?': continue
        if c1 == '?':
            res[i] = c2
        elif c1 != c2:
            return ""
    return "".join(res)

def check_pattern(barcode, pattern_len):
    code = "?"*pattern_len
    for i in range(len(barcode)//pattern_len):
        code = merge_codes(code, barcode[i*pattern_len:(i+1)*pattern_len])
        if not code: return False
    return True

def P1(barcodes: list[str]):               
    score = 0
    for barcode in barcodes:
        if len(barcode) == 1:
            score += 1
            continue
        
        for pattern_len in range(1, len(barcode)+1):
            barcode_candidate = barcode + ("?" * (pattern_len - (len(barcode) % pattern_len)))
            if check_pattern(barcode_candidate, pattern_len): 
                score += pattern_len
                break
    return score

def P2(barcodes: list[str]):
    barcode = "".join(barcodes)
    
    if len(barcode) == 1:
        return 1
    
    for pattern_len in range(1, len(barcode)+1):
        barcode_candidate = barcode + ("?" * (pattern_len - (len(barcode) % pattern_len)))
        if check_pattern(barcode_candidate, pattern_len): 
            return pattern_len
    

def main():
    with open('input.txt', 'r') as f:
        barcodes = f.read().splitlines()

    p2 = True
        

    print(P2(barcodes) if p2 else P1(barcodes))

if __name__ == "__main__":
    main()