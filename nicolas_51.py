def nicolas(nicolassalgado):
    nicolassalgado = ''.join(sorted(nicolassalgado, key=lambda c: (-c.islower(), c)))
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('aBcdE'))
