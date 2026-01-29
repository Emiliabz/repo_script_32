#Se o carro ultrapassar 80km/h mensagem "VocÃª foi multado" + calcular multa

velocidade = float(input('Qual Ã© a velocidade atual do carro? '))
if velocidade > 80:
    print('MULTADO! VocÃª excedeu o limite permitido que Ã© de 80km/h')
else:
    velocidade = velocidade < 80
    print('VocÃª estÃ¡ dentro da velocidade de 80km/h')
    excedente = velocidade > 80
    multa = excedente * 7
    print(f'VocÃª deve pagar uma multa de R${multa:.2f}!')
print('Tenha um bom dia! Dirija com seguranÃ§a.')
