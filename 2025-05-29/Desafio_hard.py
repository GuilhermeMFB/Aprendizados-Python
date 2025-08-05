altura = float (input(f"Digite qual é a altura:"))
largura = float (input(f"Digite qual é a largura:"))
comprimento = float (input(f"Digite o comprimento:"))
consumo = float (input(f"Agora digite qual é o consumo médio diário em litros:"))
capacidade = (altura*largura*comprimento)/1000
autonomia = capacidade/consumo
if autonomia <2:
    print(f"Esta tendo um consumo elevado de {autonomia}!")
elif autonomia >=2 and autonomia <=7:
    print (f"Esta tendo um consumo moderado de {autonomia}")
elif autonomia >7:
    print (f"Esta tendo um consumo resuzido de {autonomia}!")
