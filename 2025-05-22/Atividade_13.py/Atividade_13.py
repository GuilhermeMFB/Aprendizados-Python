nome = str (input ("Olá, qual é o seu nome?:"))
idade = int (input (f"Tudo bem {nome}? para usar o transporte publico gatruito, é preciso ter 70 anos ou mais, qual é sua idade?:"))
if idade>=70:
    print ("Ok, então você tem direito ao transporte público gratuito!")
else:
    print("Então infelizmente você não pode usar o transporte publico gratuito")
