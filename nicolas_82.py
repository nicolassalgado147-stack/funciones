def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch in '01')
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('a010b'))
