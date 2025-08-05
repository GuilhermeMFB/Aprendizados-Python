def soma (n1,n2):
    soma = n1+n2
    return soma
def subtracao (n1,n2):
    sub = n1+n2
    return sub
print ("Bem vindo a calculadora")
num1= int(input("Digite o primeiro numero: "))
num2= int (input("Digite o segundo numero: "))
op = int (input("Digite 1 para somar e 2 para subtrair"))
if op == 1:
    print (f"o valor de soma {num1} + {num2} é {soma(num1,num2)}")
elif op ==2:
    print (f"o valor da subtração {num1} - {num2} = {subtracao(num1,num2)}")
else:
    print ("Comando invalido!!")
    