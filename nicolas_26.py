def nicolas(nicolassalgado):
    import math
    nicolassalgado = math.gcd(*nicolassalgado)
    return nicolassalgado

if __name__=='__main__':
    print(nicolas((24,36)))
