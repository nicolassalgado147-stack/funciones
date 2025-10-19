def nicolas(nicolassalgado):
    nicolassalgado = ''.join(sorted(nicolassalgado, key=lambda s: len(s)))
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(['uno','dos','tres']))
