def nicolas(nicolassalgado):
    from math import sqrt
    nicolassalgado = [int(sqrt(x)) for x in nicolassalgado]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,4,9,16]))
