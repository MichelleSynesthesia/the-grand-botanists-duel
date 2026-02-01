# In questo file ci sono la logica di gioco e le schermate personalizzate del minigame delle viti (puzzle)


# Vine puzzle logic
init python:
    import random

    class VineTile:
        def __init__(self, type, rotation=0, locked=False):
            self.type = type # 'straight', 'elbow', 'cross', 't', 'start', 'end'
            self.rotation = rotation
            self.locked = locked # If true, the player can't rotate that vine tile

        # Helper to get connections based on current rotation
        def get_connections(self):
            """Restituisce le connessioni della tile in base alla sua rotazione attuale.
            
            Le connessioni sono rappresentate da una lista di elementi, i cui valori indicano rispettivamente
            la connessione Nord, Est, Sud, Ovest
            """
            ...


    class VineGame:
        def __init__(self):
            self.width = 4
            self.height = 3
            self.grid = []
            self.solved = False # N.B. ridondante
            self.setup_level()

        def setup_level(self):
            ...

        def rotate_tile(self, index):
            ...

        def get_tile(self, x, y):
            ...

        def check_win(self):
            ...

                



# Istanzia l'oggetto di gioco. Questo oggetto è disponibile globalmente nel progetto.
default vine_game = VineGame()

# Schermata UI
screen vine_puzzle():
    modal True
    zorder 100
    
    frame:
        xalign 0.5 yalign 0.5
        background Solid(COLOR_UI_DARK)
        padding (40, 40)

        vbox:
            spacing 20
            xalign 0.5

            text "CONNETTI LE RADICI!" color COLOR_ELARA_GREEN size 40 bold True xalign 0.5

            frame:
                xsize 600
                ysize 450
                padding (0, 0)
                background Frame("vine_bg.png", 0, 0)

                grid vine_game.width vine_game.height:
                    spacing 0 
                    
                    for i in range(len(vine_game.grid)):
                        $ tile = vine_game.grid[i]
                        
                        button:
                            xsize 150
                            ysize 150
                            
                            # Il btn è trasparente così possiamo vedere l'img sottostante
                            background None 
                            
                            add "vine_[tile.type].png":
                                xalign 0.5 yalign 0.5
                                rotate tile.rotation

                            action Function(vine_game.rotate_tile, i) 


            textbutton "ATTIVA CRESCITA":
                xalign 0.5
                xsize 400
                ysize 80
                
                text_xalign 0.5
                text_yalign 0.5
                text_size 35
                text_bold True

                background (Solid(COLOR_ELARA_GREEN) if vine_game.solved else Solid("#555555"))
                text_color (COLOR_WHITE if vine_game.solved else "#AAAAAA")

                # L'azione
                action If(vine_game.solved, Return("success"), None)
