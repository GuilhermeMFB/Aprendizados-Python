nota = int (input("Qual nota você tirou na prova?:"))
if nota>=9:
    print ("Parabéns, você tirou uma nota excelente!")
elif nota >= 7 and nota <= 8:
    print ("Você tirou uma nota boa")
elif nota >= 5 and nota <= 6:
    print ("Você tirou uma nota satisfatória")
elif nota >= 3 and nota <= 4:
    print ("Você tirou uma nora ruim!")
elif nota <=2: 
    print ("Você tirou uma nota péssima!")