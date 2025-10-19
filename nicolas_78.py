def nicolas(nicolassalgado):
    nicolassalgado = ''.join(sorted(set(nicolassalgado)))
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('banana'))
