def nicolas(nicolassalgado):
    nicolassalgado = {x:nicolassalgado.count(x) for x in set(nicolassalgado)}
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('aaabbc'))
