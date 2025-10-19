def nicolas(nicolassalgado):
    nicolassalgado = sorted(nicolassalgado, key=lambda x: (len(str(x)), x))
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([10,2,333,44]))
