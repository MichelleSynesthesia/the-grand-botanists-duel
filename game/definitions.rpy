# In questo file inseriamo costanti, personaggi, immagini e configurazioni

init python:
    COLOR_BLACK = "#000000"
    COLOR_WHITE = "#ffffff"
    COLOR_TRANSPARENT_WHITE = "#ffffff22"
    COLOR_ELARA_GREEN = "#2ecc71"
    COLOR_ARTHUR_GRAY = "#95a5a6"
    COLOR_KIP_BLUE = "#3498db"
    COLOR_NVL_DARK_GREEN = "#145A32"
    COLOR_UI_DARK = "#2c3e50cc"

    name_elara = "Elara"
    name_elara_formal = "Sig.ra Vance"
    name_arthur_full = "Arthur Sterling"
    name_arthur_first = "Arthur"
    name_arthur_short = "Sterling"
    name_arthur_formal = "Sig. Sterling"
    name_kip = "Kip"
    tech_silencer = "Silenziatore Mark IV"
    tech_silencer_short = "Silenziatore"

    config.mouse = {
        'default': [('gui/cursor_arrow.png', 0, 0)],
        'button': [('gui/cursor_hand.png', 0, 0)]
    }

# Variabili
# Definiamo queste variabili per tracciare se il giocatore ha già tentato l'opzione sbagliata, così possiamo nasconderla nel menu successivo.
default tried_high_pitch_attack = False
default tried_brute_force = False


# Transizioni Ren'Py
define flash = Fade(0.1, 0.0, 0.5, color=COLOR_WHITE)
define slow_fade = Fade(1.0, 0.0, 1.0)

# Posizioni personalizzate
transform drone_spot:
    xalign 0.5
    yalign 0.1

transform left_spot:
    xalign 0.1
    yalign 1.0

# La persona principale sul lato destro (più vicina al centro)
transform right_spot_inner:
    xalign 0.75
    yalign 1.0

# La persona secondaria sul lato destro (più esterna)
transform right_spot_outer:
    xalign 0.95
    yalign 1.0

# Personaggi
define e = Character(name_elara, color=COLOR_ELARA_GREEN)
define a = Character(name_arthur_full, color=COLOR_ARTHUR_GRAY)
define k = Character(name_kip, color=COLOR_KIP_BLUE)
define narrator = Character(None, what_italic=True)
define n_nvl = Character(None, kind=nvl, what_italic=True, what_color=COLOR_NVL_DARK_GREEN)

# Immagini
# Copertine (iniziale e finale)
image bg start = "bg start.png"
image bg end = "bg end.png"

# Sfondi
image bg city = "bg city.png"
image bg greenhouse = "bg greenhouse.png"
image bg greenhouse laser = "bg greenhouse laser.png"
image bg greenhouse laser vines = "bg greenhouse laser vines.png"

# Oggetti
image drone = "drone.png"
image drone red = "drone red.png"

# Personaggi - Elara
image elara normal = "elara normal.png"
image elara happy = "elara happy.png"
image elara thinking = "elara thinking.png"
image elara angry = "elara angry.png"
image elara surprised = "elara surprised.png"

# Personaggi - Kip
image kip happy = "kip happy.png"
image kip thinking = "kip thinking.png"
image kip sad = "kip sad.png"
image kip scared = "kip scared.png"
image kip focused = "kip focused.png"
image kip awed = "kip awed.png"
image kip frustrated = "kip frustrated.png"

# Personaggi - Arthur
image arthur happy = "arthur happy.png"
image arthur worried = "arthur worried.png"
image arthur disgusted = "arthur disgusted.png"
image arthur stern = "arthur stern.png"
image arthur stunned = "arthur stunned.png"
image arthur disbelief = "arthur disbelief.png"

# Dadi
image dice_1 = "dice_1.png"
image dice_2 = "dice_2.png"
image dice_3 = "dice_3.png"
image dice_4 = "dice_4.png"
image dice_5 = "dice_5.png"
image dice_6 = "dice_6.png"
image dice_unknown = "dice_unknown.png"

# Audio
define audio.music_greenhouse = "audio/music_greenhouse.mp3"
define audio.music_tension = "audio/music_arthur_tension.mp3"
define audio.music_battle = "audio/music_battle.mp3"
define audio.music_victory = "audio/music_victory.mp3"