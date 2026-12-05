barcodes = open(0).read().split()

tot = 0
for barcode in barcodes:
    for instructions in range(1, len(barcode)+1):
        padded = barcode + '?' * (instructions - len(barcode) % instructions)
        if all([len(set(padded[i::instructions]) - {'?'}) <= 1 for i in range(instructions)]):
            tot += instructions
            break
print(tot)
