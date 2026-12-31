# Hashmap - Bidirectional Mapping
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split() #Converts the string into a list of words
        if len(pattern) != len(words): #Checks whether characters and words have equal counts
            return False
        char_to_word = {} #Creates a character-to-word HashMap
        word_to_char = {} #Creates a word-to-character HashMap
        for char, word in zip(pattern, words):
            # Checks whether the character was previously mapped and Checks whether the character maps to a different word 
            if char in char_to_word and char_to_word[char] != word:
                return False
            # Checks whether the word was previously mapped and Checks whether the word maps to a different character
            if word in word_to_char and word_to_char[word] != char:
                return False
            char_to_word[char] = word # Stores the character-to-word mapping
            word_to_char[word] = char # Stores the word-to-character mapping
        return True # All mappings are consistent

        