with open('Codingal.txt', 'w') as file:
    file.write("Hi I am penguin and I am 1 year old.")
file.close()
with open('Codingal.txt', 'r') as file:
    data = file.readlines()
    print("Words in this file are.........")
    for line in data:
        word = line.split()
        print(word)
file.close()



outputfile = open('Updatedtxt.file', 'w')
inputfile = open('Repeated.txt', 'r')
lines_seen_so_far = set()
print("Eliminating duplicating lines........")
for line in inputfile:
    if line not in lines_seen_so_far:
        outputfile.write(line)
        lines_seen_so_far.add(line)
inputfile.close()
outputfile.close()
