nome = input('Digite seu nome completo: ')
separado = nome.split()
print(f'seu primeiro nome e {separado[0]}')
print(f'seu ultimo nome e {separado[len(separado)-1]}')