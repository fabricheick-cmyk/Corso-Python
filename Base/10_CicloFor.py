"""
   Ciclo for e funzione range()
   es:
   range(5) -> genera i numeri da (0 a 4)
   range(6) -> genera i numeri da (0 a 5)
   range(2, 7, 2) -> genera i numeri da (2, 4, 6)

   print('ciao')
   print('ciao')
   print('ciao')
   print('ciao')
   print('ciao')

   for valore default(i) in range(5):
       print(f'messaggio: {i}')
"""
for i in range(5):
    print(f'sono il numero: {i}')

# esempio 1
studenti = ["Mario", "Luca", "Cheick", "Terry", "Maria", "Rudy", "Valentina"]

for studente in studenti:
    print(f'Mi chiamo: {studente}')

numeri = 5

print(f'\nTavolo di moltiplicazione {numeri}\n')
for i in range(0, 14):
    risultato = numeri * i
    print(f"{numeri} x {i} = {risultato}")


print(f'\nTavolo di moltiplicazione completa da 1 a 10{numeri}\n')
for i in range(1, 12):
    for j in range(1, 12):
     print(f'{i} x {j} = [i * j]', end='\n')
    risultato = i * j
    print(f"{i} * {j} = {risultato}")