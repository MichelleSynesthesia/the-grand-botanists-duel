# Strutture di dati in Python 

# Liste: insieme ordinato e modificabile di elementi
frutta = ["mela", "banana", "ciliegia"]
print(frutta)
print(frutta[0]) # mela




# Tuple: insieme ordinato e immutabile di elementi
coordinate = (10, 20)
print(coordinate)
print(coordinate[0]) # 10

coordinate = (30, 40)
print(coordinate) # Questo funziona perché stiamo riassegnando la stessa variabile
# coordinate[0] = 30 # Questo genera un errore perché le tuple sono immutabili




# Set: insieme non ordinato e modificabile di elementi unici
giocattoli = {"auto", "doll", "puzzle"}
print(giocattoli)
# print(giocattoli[0]) # Questo genera un errore perché i set non sono indicizzati
giocattoli.add("palla")
print(giocattoli)

giocattoli.add("puzzle")
print(giocattoli)




# Dizionari
animali = {"cane": "bark", "gatto": "meow", "mucca": "moo"}
print(animali)
print(animali["cane"]) # bark

