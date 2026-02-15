
VECTOR_CACHE = []

def store(item):
    VECTOR_CACHE.append(item)

def retrieve(query):
    return [x for x in VECTOR_CACHE if query in x]
