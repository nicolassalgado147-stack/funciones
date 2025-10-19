def nicolas(nicolassalgado):
    nicolassalgado = ''.join(reversed(nicolassalgado.split()))
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('uno dos tres'))
