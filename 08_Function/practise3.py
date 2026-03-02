def countVowConso(userInput):
    vowels = "aeiouAEIOU"   # no commas, no spaces
    countVowel = 0
    countConsonants = 0

    for eachChar in userInput:
        if eachChar.isalpha():
            if eachChar in vowels:
                countVowel += 1
            else:
                countConsonants += 1

    return countVowel, countConsonants


# function call
vowels, consonants = countVowConso("Saumya Singh")
print(vowels, consonants)