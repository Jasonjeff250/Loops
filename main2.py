#input from the user
word=input("Enter a word to reverse: ")
#var to store the reversed word
reversed_word=""
#loop-check each character in the word
for char in word:
    #reverse each character position
    reversed_word=char+reversed_word
#results
print(f"The reversed word is: {reversed_word}")