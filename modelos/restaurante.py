class Restaurante:
    nome = ''
    categoria = ''
    ativo = False

restaurante_novo = Restaurante ()
restaurante_velho = Restaurante()

restaurantes = [restaurante_novo,restaurante_velho]
print()
print(restaurantes)


class Musica:
    nome = ''
    cantor = ''
    produtora = ''

musica_nova = Musica ()
musica_antiga = Musica ()
lancamento = Musica ()


musica_nova.nome = 'Hino'
musica_nova.cantor = 'Fernandinho'
musica_nova.produtora = 'Jesus é o Caminho'

print()
print (musica_nova.nome)

musica_antiga.nome = 'Tudo é Perda'
musica_antiga.cantor = 'Felipe Rodrigues'
musica_antiga.produtora = 'Jesus é o Caminho'

print()
print(musica_antiga.nome)


lancamento.nome = 'Deus da Minha Vida'
lancamento.cantor = 'Talles Roberto'
lancamento.produtora = 'Jesus é o Caminho'

print()
print(lancamento.nome)
