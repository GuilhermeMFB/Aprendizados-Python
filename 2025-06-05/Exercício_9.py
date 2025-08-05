temp = float(input("Digite a temperatura: "))
if temp <= 37.2:
    print("A temperatura normal")
elif 37.3 <= temp <= 38:
    print("Esta em estado febril")
elif 38.1 <= temp <= 39:
    print("Esta com febre")
else:
    print("Esta com febre alta")
   
   