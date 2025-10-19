def nicolas(nicolassalgado):
    nicolassalgado = ''.join(sorted(nicolassalgado, reverse=True))
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('abcde'))
