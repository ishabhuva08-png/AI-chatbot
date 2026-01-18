#write a function that takes a string and returns the count of vowels and consonants separately

def func(userinput):
    vowels="aeiouAEIOU"

    countvowel = 0
    countconsonants = 0

    for eachchar in userinput:
        if(eachchar.isalpha()):
         if(eachchar in vowels):
            countvowel = countvowel+1
         else:
            countconsonants+=1
    return countvowel,countconsonants

#function call
vowels,consonants=func("isha bhuva")
print(vowels,consonants)