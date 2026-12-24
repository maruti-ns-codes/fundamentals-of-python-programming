#Searching Within Strings in Python
# in
message = "Hello dear colliegues and learns"
print("dear" in message)
print("dears" in message)

#find()
print(message.find("dear"))
print(message.find("dears"))

#index()
print(message.index("dear"))
#print(message.index("dears"))

#count()
print(message.count("e"))

#Using startswith() and endswith()
print(message.startswith("dear"))
print(message.startswith("Hello"))
print(message.endswith("Hello"))
print(message.endswith("learns"))
