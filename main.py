
#TODO 1. Create a dictionary in this format:
#{"A": "Alfa", "B": "Bravo"}

import pandas
nato_list = pandas.read_csv("nato_phonetic_alphabet.csv")
#print(nato_list)

nato_dict = {row.letter:row.code for (index,row) in nato_list.iterrows()}
#print(nato_dict)

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

word = input("Enter a word: ").upper()
letters = [letter for letter in word]
#print(letters)
phonetic_list = [nato_dict[letter] for letter in letters]
print(phonetic_list)
