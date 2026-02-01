label start:

    scene bg start with slow_fade
    
    play music music_greenhouse fadein 2.0

    pause 2.0


    # INTRODUZIONE NVL

    # Pulisce qualsiasi testo NVL precedente per sicurezza
    nvl clear

    scene bg city with slow_fade
    n_nvl "La città è una distesa tentacolare di cemento grigio e acciaio freddo. Qui l'unica divinità venerata è l'efficienza."

    scene bg greenhouse with dissolve
    n_nvl "Tuttavia, all'ombra delle torri più alte, un ostinato pezzo di verde si rifiuta di morire."
    n_nvl "Questa serra è più che semplice vetro e terra. È un santuario. Una ribellione di radici e foglie contro un mondo asfaltato."
    n_nvl "Ma oggi, il mondo grigio è venuto a riprendersela."
    
    nvl hide
    with dissolve
    

    # SCENA 1: il setup
    show elara normal at left_spot with dissolve
    e "Ok, [name_kip]. Prova audio. Come sono le frequenze?"

    show kip frustrated at right_spot_inner with moveinright
    k "Fluttuanti. I condensatori al muschio mantengono la carica, ma la rete cittadina è rumorosa oggi. Troppa staticità."

    show elara thinking
    e "Sono i lavori in fondo all'isolato. Stanno nuovamente versando cemento."

    show kip scared
    k "[name_elara]... guarda i sensori. Quello non è un normale rumore da cantiere."

    stop music fadeout 2.0
    
    # Usa il flash per mostrare che l'atmosfera cambia improvvisamente
    show bg greenhouse with flash
    "Il ronzio del giardino si spegne. Un silenzio freddo e meccanico invade la stanza."

    # SCENA 2: L'antagonista arriva
    hide kip with moveoutright

    play music music_tension fadein 1.0

    show arthur happy at right_spot_inner with moveinright
    a "Affascinante."

    show arthur disgusted
    a "Mi era stato detto che questo luogo era un 'pericolo per la comunità', ma non avevo capito fosse una giungla."

    menu:
        "Sii sarcastica.":
            show elara normal
            e "Preferiamo 'ecosistema biodiverso', [name_arthur_short]. Cerca di stare al passo."
            show arthur happy
            a "La terminologia è irrilevante quando arriva il bulldozer."

        "Sii appassionata.":
            show elara angry
            e "Non è un pericolo, è una casa! Qualcosa che tu non capiresti."
            show arthur happy
            a "Io capisco la struttura. Non capisco il caos."

        "Sii diplomatica.":
            show elara normal
            e "[name_arthur_formal], se si guarda intorno, vedrà il valore che questo posto porta al settore."
            show arthur happy
            a "Il valore si calcola su un foglio di calcolo, [name_elara_formal]. Non guardando i fiori."

    show elara angry
    e "È un giardino, [name_arthur_short]. E lei sta violando una proprietà privata. L'avviso di sfratto dice che abbiamo tempo fino a venerdì."

    a "L'efficienza non aspetta venerdì, [name_elara_formal]."
    
    show arthur disgusted
    a "Guardi qui. Terra sul pavimento. Polline nell'aria. È... insalubre."
    a "Oggi sono qui per correggere l'equazione."

    show kip scared at right_spot_outer with moveinright
    k "[name_elara]! Sta dispiegando qualcosa!"

    # Nascondi brevemente i personaggi per concentrarti sull'ingresso del drone
    hide elara
    hide arthur
    hide kip
    with dissolve

    show drone at drone_spot with moveintop

    a "Questo è il [tech_silencer]. Emette una frequenza che neutralizza la velocità di crescita organica. Mette le 'erbacce' a dormire. Permanentemente."

    # Riporta i personaggi ai loro posti
    show elara angry at left_spot
    show arthur happy at right_spot_inner
    with dissolve

    e "Hai intenzione di silenziare il mio giardino?"

    a "Ho intenzione di portare ordine in questo rumore."

# Battaglia 1: Il ronzio

    e "[name_kip], potenzia l'amplificatore! Ho bisogno di entrare in risonanza con la quercia centrale."

    show kip focused at right_spot_outer with moveinright
    k "Il drone emette un fischio acuto! Sta bloccando il segnale!"

    a "Il [tech_silencer_short] è schermato contro le alte frequenze. Le tue viti a traliccio sono inutili."
    
    show elara thinking
    "[name_elara] pensa: Sta bloccando le note alte. Devo scendere in basso."

label battle_phase_1_loop:

    menu:
        "Usa 'Raggio di Sole soprano' (tono alto)" if not tried_high_pitch_attack:
            jump failed_attack_1

        "Usa 'Impulso radice basso' (tono basso)":
            jump success_attack_1

label failed_attack_1:
    $ tried_high_pitch_attack = True

    show elara angry
    e "Prendi questo! Scintillio ad alta frequenza!"
    show drone with flash
    "Il suono rimbalza inoffensivo contro lo scudo del drone."
    a "Prevedibile. Il caos cerca sempre di urlare. L'ordine aspetta semplicemente."
    e "Dannazione... non funziona!"
    show kip focused
    k "[name_elara]! Prova i bassi! Scuoti il pavimento, non l'aria!"
    
    jump battle_phase_1_loop

label success_attack_1:
    stop music fadeout 0.5
    play music music_battle fadein 0.5

    show elara angry
    e "Vediamo come gestisci il ritmo della terra. SGANCIA IL BASSO!"

    # vpunch scuote l'intero schermo verticalmente per un impatto pesante
    with vpunch 
    "[name_elara] sbatte il suo bastone a terra. Un ronzio profondo e vibrante scuote le assi del pavimento."

    show arthur worried
    a "Cosa? Il pavimento... sta vibrando. Il giroscopio del mio drone si sta destabilizzando!"

    show kip happy at right_spot_outer
    k "Funziona! Le radici sotto il pavimento si stanno espandendo! Stanno afferrando il drone!"

    jump battle_phase_2


# Battaglia 2: L'algoritmo di prevedibilità

label battle_phase_2:

    show arthur stern
    a "Forza bruta impressionante. Ma manca di finezza."

    "Arthur tocca il suo orologio. Il drone si stabilizza."

    show drone with flash
    "Il ronzio del drone cambia tonalità. Diventa un battito ritmico e pulsante."

    show kip scared
    k "Oh no. Lo schema è cambiato. Non sta più solo bloccando il rumore. Sta ascoltando."

    show elara thinking
    e "Ascoltando cosa?"

    show kip focused
    k "*Te*. Sta eseguendo un algoritmo predittivo. Sa che proverai una contro-frequenza e sta pre-regolando i suoi scudi per adattarsi al tuo ritmo!"

    a "Il caos è solo un dato complesso che non è stato ancora analizzato. Il mio [tech_silencer_short] sta ora mappando i tuoi schemi musicali."

    e "Se sta mappando gli schemi..."

    show elara normal
    e "...allora devo dargli qualcosa che non può mappare. [name_kip], ho bisogno di rumore puro, non filtrato. Totale casualità."

    k "Ricevuto! Apro i canali statici grezzi."

# Qui è dove il gioco torna se il giocatore fallisce il gioco dei dadi.
label battle_phase_2_retry:

    k "Devi colpirlo abbastanza forte da sovraccaricare il suo motore di previsione! Punta a una risonanza totale di almeno [chaos_game.target_score]!"

    # Resettiamo forzatamente l'oggetto di gioco subito prima di mostrare lo schermo. Questo assicura che sia pulito alla prima esecuzione e quando l'utente riprova
    $ chaos_game.reset_game()

    # Chiama lo schermo. Lo script si mette in pausa qui finché lo schermo non restituisce qualcosa (return).
    call screen dice_minigame

    # valutazione post minigioco
    $ outcome = chaos_game.check_outcome()

    if outcome == "victory":
        jump minigame_victory
    elif outcome == "close_fail":
        jump minigame_close
    else:
        jump minigame_fail


label minigame_fail:
    show drone with flash
    "Scateni un'esplosione di suono, ma è troppo ordinata. Il drone la devia facilmente."
    show arthur happy
    a "Il tuo 'caos' è statisticamente insignificante. Riprova, se devi."
    show kip frustrated
    k "Si è adattato troppo in fretta! Ci serve più varianza, [name_elara]! Ritmi più selvaggi!"
    jump battle_phase_2_retry

label minigame_close:
    show drone with flash
    "Il drone vacilla, le sue luci tremolano mentre lotta per predire il tuo output, ma riesce a stabilizzarsi all'ultimo secondo."
    show arthur worried
    a "Rilevata varianza insolita... compensazione."
    show kip frustrated
    k "Così vicini! È quasi andato in crash! Solo un po' più di casualità!"
    jump battle_phase_2_retry

label minigame_victory:
    show drone with vpunch
    "Scateni un torrente di rumore discordante e imprevedibile. Il pulsare ritmico del drone si dissolve in una statica frenetica."
    show arthur worried
    a "Fallimento dell'algoritmo! La mappatura predittiva mostra un margine di errore del 400%%! Cosa stai facendo?"
    show elara happy
    e "Jazz, [name_arthur_first]. Non puoi prevedere il jazz."
    show kip happy
    k "I suoi processori si stanno surriscaldando! Deve scaricare calore o friggerà!"


# Battaglia 3: I laser

label battle_phase_3:
    
    show arthur stern
    a "Basta giochi. Se non posso prevedere l'organico, lo incenerirò."

    "[name_arthur_first] tocca il suo orologio."

    hide drone
    show drone red at drone_spot with flash
    "Il drone smette di ronzare e inizia a emettere luci stroboscopiche rosse."

    scene bg greenhouse laser with fade
    show drone red at drone_spot

    show elara surprised at left_spot
    show arthur stern at right_spot_inner

    a "Il drone sta ora emettendo laser rossi in rigidi schemi a griglia. Se tocchi la luce, perdi."

    show elara thinking
    e "[name_kip], analisi! Possiamo sopraffarlo?"

    show kip scared at right_spot_outer with moveinright
    k "Assolutamente no! Quelli sono laser da taglio industriale. Se usi la forza bruta, brucerai solo le piante!"

    e "Quindi non possiamo combattere la griglia..."

    show kip focused
    k "Dobbiamo scorrere *attorno* ad essa! Come l'acqua! O... come una vite di campanella!"

label battle_phase_3_loop:

    menu:
        "Usa 'Martello di quercia' (forza bruta)" if not tried_brute_force:
            $ tried_brute_force = True
            
            "[name_elara] cerca di distruggere i laser. Il bastone rimbalza indietro. È inefficace."
            a "La violenza è inefficiente, [name_elara_formal]."
            
            jump battle_phase_3_loop

        "Usa 'Minuetto della campanella' (agilità/flusso)":
            jump success_attack_3

label success_attack_3:
    
    show elara thinking
    e "Bene. Se vuoi una griglia, ti mostrerò come la natura gestisce la geometria."

    "[name_elara] inizia a mormorare una melodia complessa e tortuosa."

    # Resetta il puzzle
    $ vine_game.setup_level()
    
    k "Devi collegare le radici dal vaso principale fino al drone. Crea un percorso!"
    
    call screen vine_puzzle
    
    # Se il giocatore ritorna, significa che ha vinto

    scene bg greenhouse laser vines with dissolve
    hide drone red

    "Viti a crescita rapida schizzano fuori dai vasi, seguendo esattamente il percorso che hai tracciato!"

    show arthur disbelief at right_spot_inner with dissolve
    a "Impossibile. La tolleranza di spazio è meno di 2 millimetri!"

    show elara happy at left_spot with dissolve
    e "La natura trova una via, [name_arthur_short]!"

    stop music fadeout 5.0

    "Le viti si avvolgono attorno alle eliche del drone e gentilmente... le fermano."
    "Il drone cade in silenzio. Ora è avvolto in un fascio fiorito di campanelle blu."

# Vittoria
    show arthur stunned
    a "..."

    # 'scene' pulisce lo schermo, quindi mostriamo di nuovo i personaggi.
    scene bg greenhouse with dissolve
    show elara happy at left_spot
    show arthur stunned at right_spot_inner

    play music music_victory fadein 2.0

    menu:
        "Vantati un po'.":
            show elara happy
            e "Sembra che il tuo [tech_silencer_short] sia appena diventato la fioriera più costosa del mondo."
            show arthur disgusted
            a "Tu... hai riutilizzato la mia tecnologia. È grottesco."

        "Cerca di educarlo.":
            show elara normal
            e "Vedi, [name_arthur_first]? L'acciaio è forte, ma le radici sono resilienti. Possono lavorare insieme."
            show arthur stunned
            a "Sembra che io abbia sottostimato la... integrità strutturale delle tue erbacce."

    show elara normal
    e "Qui ricicliamo. È quello che facciamo."

    show kip awed at right_spot_outer with moveinright
    k "Drone offline! La serra è stabile!"

    "[name_arthur_first] si sistema la cravatta. Guarda il drone coperto di fiori."

    show arthur happy
    a "Molto bene. La demolizione di oggi è cancellata. L'attrezzatura è chiaramente compromessa."

    show elara angry
    e "Non tornare, [name_arthur_short]."

    a "Oh, tornerò, [name_elara_formal]. Hai dimostrato di poter vincere una scaramuccia. Ma la città è un luogo molto grande, e io ho un sacco di cemento."

    hide arthur with moveoutright
    pause 1.0

    show elara normal
    e "Ce l'abbiamo fatta..."

    show kip happy at right_spot_inner with move
    k "Per ora. Ma [name_elara]? Quello è stato fantastico."

    show elara happy
    e "Lui vuole asfaltare il mondo, [name_kip]. Penso che dobbiamo mostrargli perché il mondo ha bisogno di respirare."

    # Investigazione
    
    scene bg investigation idle with fade
    hide elara
    hide kip
    
    e "Ha lasciato un disastro. E quel drone... sembra ancora intatto sotto i fiori."
    k "Ehi, guarda! Ha fatto cadere qualcosa mentre scappava."
    e "Diamo un'occhiata in giro prima di chiudere per la notte. Potremmo trovare qualcosa di utile."

    call investigation_loop
        
    show elara normal at left_spot
    show kip happy at right_spot_inner
    with dissolve

    e "Abbiamo tutto quello che ci serve. Prepara l'attrezzatura."
    e "Domani portiamo la battaglia alla Piazza."


    # La fine
    scene bg end with slow_fade
    stop music fadeout 3.0

    # Pausa prima di tornare al menu principale
    pause 3.0
    return


    label investigation_loop:
    
    # Mostra la schermata e aspetta un click
    call screen investigation_screen
    
    # Il risultato del click viene salvato nella variabile speciale _return
    $ result = _return

    if result == "drone":
        if found_drone_intel:
            k "Ho già estratto il chip di memoria. È fritto, ma recuperabile."
        else:
            $ found_drone_intel = True
            k "Wow! I servomotori sono intatti. E... aspetta..."
            k "C'è un chip di memoria criptato qui dentro. Posso decodificarlo al laboratorio!"
            e "Ottimo lavoro, [name_kip]. Sapremo le loro prossime mosse."
    
    elif result == "tablet":
        if found_tablet_intel:
            e "È solo propaganda aziendale e orari di demolizione. Che tristezza."
        else:
            $ found_tablet_intel = True
            "Raccogli il dispositivo olografico che Arthur ha fatto cadere."
            e "È un programma di demolizione. Guarda qui: 'Progetto Piazza Grigia - Fase 2'."
            e "Vogliono cementificare la fontana centrale domani a mezzogiorno!"
            k "Dobbiamo fermarli!"

    elif result == "exit":
        if found_drone_intel and found_tablet_intel:
            "Hai trovato tutti gli indizi importanti."
            return # Esce dal loop e torna alla storia principale
        else:
            e "Non dovremmo andarcene ancora. Sento che c'è qualcos'altro di utile qui."
            k "Sì! Non ho ancora controllato tutto quel rottame tecnologico!"
    
    # Ricomincia il loop per permettere altri click
    jump investigation_loop
