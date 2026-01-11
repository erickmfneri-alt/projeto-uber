print ('Calculadora de viabilidade de corridas - Uber')
valor_desejado = float(input('Qual valor mínimo que R$ você deseja ganhar por km?: R$'))
embarque = float(input('Digite o km até o local de embarque:'))
destino = float(input('Digite o km até o local de destino:'))
valor = float(input('Digite o valor total da corrida: R$:'))
km_total = embarque + destino 
custo_km = valor / km_total
if custo_km >= valor_desejado:
     print (f'Corrida viável! o custo por km é de R$ {custo_km:.2f}')
else: 
    print (f'Corrida não viável! o custo por km é de R$ {custo_km:.2f}')
