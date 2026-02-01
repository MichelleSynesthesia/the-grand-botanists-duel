# In questo file ci sono la logica di gioco e le schermate personalizzate del minigame dei dadi

init python:
    import random

    class ChaosEngine:
        def __init__(self, target_score, max_dice):
            ...

        def roll(self):
            ...

        def get_total(self):
            ...

        def check_outcome(self):
            ...

        # Questo metodo resetta la lista a vuota
        def reset_game(self):
            ...


# Variabile di stato del gioco
# Istanzia l'oggetto di gioco. Questo oggetto è disponibile globalmente nel progetto.
default chaos_game = ChaosEngine(target_score=12, max_dice=3)


# Questa è la schermata interattiva per il lancio dei dadi
screen dice_minigame():
    modal True
    zorder 100

    frame:
        xalign 0.5 yalign 0.5
        background Solid(COLOR_UI_DARK)
        padding (50, 50)

        vbox:
            spacing 25
            xalign 0.5

            # Titoli
            text "{b}PROTOCOLLO: INTRODURRE CAOS{/b}" xalign 0.5 color COLOR_WHITE size 50
            text "Risonanza Obiettivo: [chaos_game.target_score]" xalign 0.5 color COLOR_WHITE

            # Totale attuale dei punti
            $ current_total = chaos_game.get_total()
            text "Totale attuale: [current_total]" xalign 0.5 color COLOR_ELARA_GREEN size 50 outlines [(2, COLOR_BLACK, 0, 0)]

            null height 10

            # L'area visiva dei dadi
            hbox:
                spacing 30
                xalign 0.5
                for i in range(chaos_game.max_dice):
                    frame:
                        xsize 150 ysize 150
                        background Solid(COLOR_TRANSPARENT_WHITE)
                        xalign 0.5 yalign 0.5

                        # Se abbiamo già lanciato questo dado, mostra l'immagine
                        if i < len(chaos_game.current_rolls):
                            $ roll_value = chaos_game.current_rolls[i]
                            add "dice_[roll_value].png" xalign 0.5 yalign 0.5 fit "contain"
                        # Altrimenti mostra il segnaposto sconosciuto
                        else:
                            add "dice_unknown.png" xalign 0.5 yalign 0.5 fit "contain"

            null height 20

            # I bottoni
            if len(chaos_game.current_rolls) < chaos_game.max_dice:
                textbutton "Lancia i dadi":
                    xalign 0.5
                    style "confirm_button"
                    text_color COLOR_WHITE
                    text_bold True
                    text_size 50
                    text_hover_color COLOR_ELARA_GREEN
                    mouse "button"
                    action Function(chaos_game.roll)
            else:
                textbutton "ESEGUI SCHEMA CAOS":
                    xalign 0.5
                    style "confirm_button"
                    text_color COLOR_WHITE
                    text_bold True
                    text_size 50
                    text_hover_color COLOR_ELARA_GREEN
                    mouse "button"
                    action Return()


