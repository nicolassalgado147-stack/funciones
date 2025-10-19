def nicolas(nicolassalgado):
    nicolassalgado = list({k:v for k,v in enumerate(nicolassalgado)})
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(['a','b','c']))
