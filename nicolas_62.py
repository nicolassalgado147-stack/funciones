def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch.isalnum())
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('hi! 2025'))
