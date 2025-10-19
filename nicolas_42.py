def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch.isupper())
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('AbCdE'))
