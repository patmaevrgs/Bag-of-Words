#CMSC 170: BAG OF WORDS
#DESCRIPTION: Create a program that will take an input file and produce a bag-of-words representation for the text in the input file.
#SUBMITTED BY: PATRICIA MAE I. VARGAS

import re

#function that cleans/remove non-alphanum characters
def cleanword(lines):
    x = re.sub(r'[^a-zA-Z 0-9\n]', '',lines) #regex
    
    return x #returns all alphanum chars

#function that implements the bags of words
def createBow():
    with open("003.txt", "r") as file: #reads input from file
        lines = file.read().lower() #transform words to lowercase
    
    #dictionary that will contain the words:count values
    bowcount = {}
    
    text = cleanword(lines) #calls function to remove non alphanum chars
    words = text.split() #splits text into words

    totalfrequency = 0  #will contain the value of the total number of words
    
    for i in words: #for every word
        if i in bowcount: #if it's already in bowcount dictionary
            bowcount[i] += 1 #increments its frequency by 1
            totalfrequency +=1 #increments total num of words
        else:
            bowcount[i] = 1 #its frequency will be 1
            totalfrequency +=1 #increments total num of words

    print("Dictionary Size: ",len(bowcount))
    print("Total Number of Words: ",totalfrequency)

    #sorting the dictionary alphabetically
    bowlist = list(bowcount.keys()) #dict has no sort function so i turned it into a list
    bowlist.sort() #sorts
    sortedbow = {i: bowcount[i] for i in bowlist} #returns the sorted dict

    for i,j in sortedbow.items():   #prints the sorted bow in terminal
        print(i,j)

    #for writing into file
    filehandle = open("bow-output.txt","w") #opens bow-output.txt file
    filehandle.write("Dictionary Size: ")
    tempbowcount = str(len(bowcount)) #converts int to string so it could be writted into the file
    filehandle.write(tempbowcount)
    filehandle.write("\n")
    tempfreq = str(totalfrequency)
    filehandle.write("Total Number of Words: ")
    filehandle.write(tempfreq)
    filehandle.write("\n")
    for i,j in sortedbow.items():
        tempi = str(i)
        tempj = str(j)
        filehandle.write(tempi)
        filehandle.write(" ")
        filehandle.write(tempj)
        filehandle.write("\n")
    filehandle.close()

createBow()