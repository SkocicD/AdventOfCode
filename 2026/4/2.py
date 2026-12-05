barcode = open(0).read().replace('\n', '')

for instructions in range(1, len(barcode)+1):
    if all([len(set(barcode[i::instructions]) - {'?'}) <= 1 for i in range(instructions)]):
        print(instructions)
        break
