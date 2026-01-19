#creating text file

# with open("sample.txt","wt") as fh:
#     fh.write("this is a sample text file\n")
#     fh.write("it contains multiple lines")

try:
    with open("sample.txt","rt") as fh:
        contents=fh.read()
        print(contents)
except FileNotFoundError:
    print("file is not found:")
