frase = input('digite alguma frase: ').upper().strip()
print(f'nesse texto tem {frase.count('A')} letras A e \n comeca na posicao {frase.find('A')+1},\n terminando na posicao {frase.rfind('A')}')