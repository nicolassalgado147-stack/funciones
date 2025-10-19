def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch.isdigit())
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('a1b2c3'))
