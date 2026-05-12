import turtle
from random import randint

def mostra_palavra_for(palavra):
    for i in range(len(palavra)):
        print((palavra[:len(palavra) - i]))

# def mostra_palavra_rec(palavra):
#     if palavra == '':
#         return
#     print(palavra)
#     mostra_palavra_rec(palavra[:-1])
#     print(palavra)
# mostra_palavra_rec('Ola,tudo bem?')



