def nicolas(nicolassalgado):
    nicolassalgado = ''.join(word[0] for word in nicolassalgado.split())
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('Universidad Nacional'))
