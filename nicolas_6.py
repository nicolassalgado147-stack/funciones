def nicolas(nicolassalgado):
    nicolassalgado = [c for c in nicolassalgado if c.lower() in 'aeiou']
    return len(nicolassalgado)

if __name__=='__main__':
    print(nicolas('educacion'))
