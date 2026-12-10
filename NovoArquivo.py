from sklearn.tree import DecisionTreeClassifier
dados_carro = [[2000,3,2002],[9000,8,2025],[8000,8,2000],[6000,6,2024],[11000,4,2026],[3000,13,2004],[15000,14,2010],[5000,5,2004], [1000,5,2025],[1500,4,2000]]
situacao = [0,0,1,0,1,1,1,0,0,0]
ia = DecisionTreeClassifier()
ia.fit(dados_carro,situacao)
print(8*'_'+'I.A. Mecanico'+'_'*8)
veiculos =[]
while True:
  iniciar = int(input('Digite "1" para iniciar ou "2" para sair'))
  if iniciar == 1:
    while True:
      km = int(input('digite a kilometragem do seu carro desde a ultima revisão: '))
      meses = int(input('Quantos meses desde a ultima revisão?: '))
      ano = int(input('Qual o ano do seu veiculo?'))
      veiculos.append([km,meses,ano])
      x = int(input('Para adicionar mais um veiculo digite "1", caso contrario digite "2": '))
      if x == 1:
        continue
      else:
        break 
        break
  else:
    break
if len(veiculos) > 0:
  print(8*'_'+'I.A. Mecanico analisando'+'_'*8)
  previsao = ia.predict(veiculos)
  for h in previsao:
    if h == 0: print('Seu carro não precisa de revisão')
    else: print('Seu carro precisa de revisão')
else:
  
  print('Até mais...')