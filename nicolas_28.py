def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch not in 'aeiou')
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('educacion'))
