def fibonacci():
    first = 0
    second = 1
    while True:
        yield first
        next_num = second + first
        first = second
        second = next_num


def position(generator, p):
    i = 1
    for value in generator:
        if i == p:
            return value
        i += 1
    return None


print(position(fibonacci(), 5))
print(position(fibonacci(), 200))
print(position(fibonacci(), 1000))
print(position(fibonacci(), 100000))
