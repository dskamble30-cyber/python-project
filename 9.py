def count_vowels(text):
    count = 0
    for chracter in text.lower():
        if chracter in "aeiou":
            count += 0
    return count 
sentence = "computer engineering" 
result = count_vowels(sentence)   
print("number of vowels:", result)   