# In questo file ci sono la logica di gioco e le schermate personalizzate del minigame investigativo della mappa

# Variabili di stato che tracciano se il giocatore ha trovato gli indizi nella scena post-battaglia
default found_drone_intel = False
default found_tablet_intel = False

# Schermata di investigazione
screen investigation_screen():
    modal True
    
    imagemap:
        ground "bg investigation idle.png"
        hover "bg investigation hover.png"

        # Formato: (x, y, width, height)
        # 1. drone
        hotspot (0, 0, 0, 0) action Return("drone") mouse "button"

        # 2. tablet
        hotspot (0, 0, 0, 0) action Return("tablet") mouse "button"

        # 3. uscita
        hotspot (0, 0, 0, 0) action Return("exit") mouse "button"
