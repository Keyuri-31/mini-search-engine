def clean(text):
    result = ""
    for ch in text:
        if ch.isalnum() or ch == " ":
            result += ch.lower()
    return result


def tokenize(text):
    return clean(text).split()


def build_index(docs):
    index = {}
    for i in range(len(docs)):
        for word in tokenize(docs[i]):
            if word not in index:
                index[word] = set()
            index[word].add(i)
    return index


def lookup(index, word):
    return index.get(word, set())


def search_and(index, query):
    words = tokenize(query)
    if len(words) == 0:
        return set()
    result = set(lookup(index, words[0]))   # a copy, so the index's own set is never changed
    for word in words[1:]:
        result = result & lookup(index, word)
    return result


def search_or(index, query):
    result = set()
    for word in tokenize(query):
        result = result | lookup(index, word)
    return result


docs = [
    "python is fun",
    "java is fast",
    "python is popular and fast",
]

index = build_index(docs)

print(search_and(index, "python fast"))   # {2}
print(search_or(index, "python java"))    # {0, 1, 2}