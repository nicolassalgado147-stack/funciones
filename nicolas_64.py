def nicolas(nicolassalgado):
    nicolassalgado = sum(1 for ch in nicolassalgado if ch.isupper())
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('AbCDe'))
