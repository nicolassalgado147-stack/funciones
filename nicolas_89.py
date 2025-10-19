def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch.islower())
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('AbCdEf'))
