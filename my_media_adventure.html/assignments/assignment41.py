import os

print("STUDY NOTES ORGANIZER")

 
science_notes = ["Plants prepare their own food using photosynthesis process","The Earth takes 365.25 days to revolve around the sun","Chemical equilibrium is irreversible."]
 
maths_notes = ["Series is the sum of a sequence following a definite pattern","Whole numbers starts from 0","Pi has infinite number of decimal digits that do not repeat."]
 
with open("science-notes.tx1t", "w") as f:
    f.writelines(science_notes)
 
with open("maths-notes.txt1", "w") as f:
    f.writelines(maths_notes)
 
print("Sample notes files created successfully.")
 
 
with open("science-notes.txt1", "r") as f:
    for line in f:
        print(line.strip())
 

 
with open("maths-notes.txt1", "r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words ->", line.strip())


 
merged_file = "all-study-notes.txt"

 
if os.path.exists(merged_file):
    print(merged_file, "already exists.")
else:
    print(merged_file, "does not exist yet.")
 

 
if os.path.exists(merged_file):
    os.remove(merged_file)
    print("Old merged file removed.")
else:
    print("No old merged file to remove.")

 
with open(merged_file, "w") as output:
    output.write("SCIENCE NOTES\n")
 
    with open("science-notes.txt1", "r") as science:
        output.write(science.read())
 
    output.write("\nMATHS NOTES\n")
 
    with open("maths-notes.txt1", "r") as maths:
        output.write(maths.read())
 
print("Science and Maths notes merged successfully.")
 
 
print("Merged Study Notes:")
 
with open(merged_file, "r") as f:
    for line in f:
        print(line.strip())
 

print("STUDY NOTES ORGANIZER SUMMARY")
print("with open() as f: Used for safe file handling.")
print("split(): Used to count words in each line.")
print("os.path.exists(): Used to check if a file exists.")
print("os.remove(): Used to delete an old file.")
print("File Merge: Science and Maths notes combined into one file.")
