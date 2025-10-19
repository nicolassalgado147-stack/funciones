def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch not in 'aeiouAEIOU')
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('Educacion'))
