#Reading based on byte size.  I guestimated 200 bytes for the whole file

with open("Python_code_1.txt", "r") as blah:
    excerpt = blah.read(200)

print(excerpt)

#Reading the first line only:
with open("Python_code_1.txt", "r") as woohoo:
    first = woohoo.readline()

print(first)
