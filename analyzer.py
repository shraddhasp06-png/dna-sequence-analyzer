file = open("sample.fasta", "r")

lines = file.readlines()

sequence = lines[1].strip()

file.close()

length = len(sequence)

a_count = sequence.count("A")
t_count = sequence.count("T")
g_count = sequence.count("G")
c_count = sequence.count("C")

print("Length:", length)
print("A:", a_count)
print("T:", t_count)
print("G:", g_count)
print("C:", c_count)
gc = g_count + c_count

gc_percent = (gc / length) * 100

print("GC Content:", round(gc_percent, 2), "%")
complement = ""

for base in sequence:
    if base == "A":
        complement += "T"
    elif base == "T":
        complement += "A"
    elif base == "G":
        complement += "C"
    elif base == "C":
        complement += "G"

reverse_complement = complement[::-1]

print("Reverse Complement:", reverse_complement)