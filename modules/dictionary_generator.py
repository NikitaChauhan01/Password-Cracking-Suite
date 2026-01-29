def generate_dictionary(words):
    mutations = []

    for word in words:
        mutations.append(word)
        mutations.append(word + "123")
        mutations.append(word.capitalize())
        mutations.append(word.replace("a", "@"))
        mutations.append(word + "2024")

    return list(set(mutations))




def save_dictionary(wordlist):
    with open("wordlists/generated_dictionary.txt", "w") as f:
        for word in wordlist:
            f.write(word + "\n")
