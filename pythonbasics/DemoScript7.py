names = ["suren", "ramya", "daya", "sneha", "suren"]
print(names)

empData = ["ramya", 25, "developer", 50000.50]

"""
ordered 
mutable
allows duplicate values
index based operations
"""
print((names[0])) #suren
names[0] = "suresh"
print(names)

names.append("soumya") #adds the value at the end of the list
print(names)

# i want to add at a specific index insert method index position & value that needs to be instered
names.insert(0, "lucky")
print(names)

names.remove("lucky")
print(names)
