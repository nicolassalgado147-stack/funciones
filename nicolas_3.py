def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch.isalpha())
    return nicolassalgado[::-1]

if __name__=='__main__':
    print(nicolas('a1b2c3'))
