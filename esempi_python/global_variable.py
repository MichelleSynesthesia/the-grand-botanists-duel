# Variabili globali

punti_vita = 70

def curare_punti_vita(quantita):
    global punti_vita # Indica che vogliamo usare la variabile globale, altrimenti Python la cerca nel contesto locale della funzione (e non trovandola lancia un errore)
    punti_vita += quantita
    if punti_vita > 100:
        punti_vita = 100
    print(f"Punti vita attuali: {punti_vita}")


if __name__ == "__main__": # se esegue solo se stai eseguendo questo file direttamente e non tramite un import in un altro file
    curare_punti_vita(20)













# Di solito non si utilizzano le variabili globali (bad practice)
# È meglio passare le variabili come argomenti alle funzioni o utilizzare classi per gestire lo stato

class Giocatore:
    def __init__(self, nome):
        self.nome = nome
        self.punti_vita = 70 # esempio

    def curare_punti_vita(self, quantita):
        self.punti_vita += quantita
        if self.punti_vita > 100:
            self.punti_vita = 100
        print(f"Punti vita attuali di {self.nome}: {self.punti_vita}")


if __name__ == "__main__":
    giocatore1 = Giocatore("Giocatore 1")
    giocatore1.curare_punti_vita(20)

