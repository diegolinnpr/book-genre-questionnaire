#project 1
#List of genres
autobiography = 0
sci_fi = 0
high_fantasy = 0
dystopian = 0

print("Take this questionare and we will reccomend you a genre(s) and book to read.")

#general questions (Have the possibility of assigning points to any of the genres)
generalq1 = input("Do you like to read fiction?\nYes or No\n")
if generalq1.lower() == "yes":
    sci_fi += 1
    high_fantasy += 1
    dystopian += 1
elif generalq1.lower() == "no":
    autobiography += 1


#Multiple Choice
m1 = input("Which of these descrpitions sounds the most appealing to you?:\n1. A book full of lasers\n2. A book full of government corruption\n3. A book full of Magic\n4. A book about great people from the past\nEnter 1, 2, 3 or 4\n")
if m1 == "1":
    sci_fi +=1
elif m1 == "2":
    dystopian += 1
elif m1 == "3":
    high_fantasy += 1
elif m1 == "4":
    autobiography += 1
else:
    print("Invalid Answer moving on")

m2 = input("Which of the descriptions sounds the most appealing to you:\n1. A funny memoir about a persons life\n2. A suspensful book full of action\n3. A book of fantastical kingdoms and politics\n4. A book full of space exploration and aliens\nEnter 1, 2, 3 or 4\n")
if m2 == "1":
    autobiography +=1
elif m2 == "2":
    dystopian += 1
elif m2 == "3":
    high_fantasy += 1
elif m2 == "4":
    sci_fi += 1
else:
    print("Invalid Answer moving on")

m3 = input("What do you value in a book you read?\n1. Escapism\n2. Real World Implications\n3. Speculative technology\n4. Cautionary Futures and Themes\nEnter 1, 2, 3 or 4\n")
if m3 == "1":
    autobiography +=1
elif m3 == "2":
    dystopian += 1
elif m3 == "3":
    high_fantasy += 1
elif m3 == "4":
    sci_fi += 1
else:
    print("Invalid Answer moving on")
    
m4 = input("What world do you wanna live in?\n1. One with magic and swords\n2. One with resistance and hope\n3. One with starships and interplanetary civilizations\n4. The one we are in now\nEnter 1, 2, 3 or 4\n")
if m4 == "1":
    autobiography +=1
elif m4 == "2":
    dystopian += 1
elif m4 == "3":
    high_fantasy += 1
elif m4 == "4":
    sci_fi += 1
else:
    print("Invalid Answer moving on")
    
if sci_fi >= autobiography and sci_fi >= high_fantasy and sci_fi == dystopian:
    print("Your recommended genres to read were Science Fiction and Dystopian, we recommend Pierce Brown and his book series: Red Rising!")

if sci_fi >= autobiography and sci_fi >= high_fantasy and sci_fi > dystopian:
    print("Your recommended genre is Science Fiction, we recommend Ready Player 1 by Ernest Cline")

if high_fantasy >= autobiography and high_fantasy >= sci_fi and high_fantasy >= dystopian:
    print("Your recommended genre to read is high fantasy, we recommend Robert Jordan and his book series: The Wheel of Time.")

if dystopian >= autobiography and dystopian > sci_fi and dystopian >= high_fantasy:
    print("Your recommended genre to read is dystropian, we recommend Suzanne Collins and her book series: The Hunger Games.")

if autobiography >= sci_fi and autobiography >= high_fantasy and autobiography >= dystopian:
    print("Your reccomended genre to read is Autobiography and your recommended book is Trevor Noah and his autobiography: Trevor Noah.")
