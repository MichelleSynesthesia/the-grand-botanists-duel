# Progetto: the grand botanists duel

> **Genere:** Visual Novel / Solarpunk  
> **Tema:** Solarpunk vs. distopia burocratica
> **Motore:** Ren'Py

## Panoramica della Storia

**The Grand Botanists Duel** è una visual novel ambientata in un futuro distopico dove l'efficienza urbana e il cemento hanno quasi completamente cancellato la natura. La città è una distesa grigia governata da rigidi algoritmi, ma all'ombra dei grattacieli sopravvive un'ultima serra ribelle.

La storia segue **Elara**, una custode che usa la musica e le frequenze sonore per stimolare la crescita delle piante ("bioluminescenza sonica"), e il suo assistente tecnico **Kip**.

Il conflitto esplode quando **Arthur**, un burocrate ossessionato dall'ordine e dall'igiene, arriva per "correggere l'equazione" e demolire la serra usando droni e tecnologie di soppressione sonora.

### Personaggi Principali

- **Elara:** La protagonista. Passionale, protettiva e ribelle. Combatte usando un bastone che emette frequenze musicali (bassi, acuti, jazz) per manipolare la flora.
- **Kip:** Il supporto tecnico. Un giovane geniale ma ansioso. Gestisce i macchinari, hackera i droni e fornisce analisi in tempo reale.
- **Arthur:** L'antagonista. Rappresenta la Città. Freddo, calcolatore e disgustato dalla natura ("caos organico"). Cerca di imporre ordine attraverso la tecnologia.

---

## Funzionalità Attuali (Script.rpy)

Alla fine del corso base il progetto includerà:

1.  **Intro NVL:** Narrazione atmosferica che stabilisce il tono "Cemento vs Natura".
2.  **Sistema di scelte dinamiche:** Il giocatore può scegliere l'atteggiamento di Elara (sarcastica, appassionata, diplomatica).
3.  **Battle System Narrativo:**
    - Combattimento basato su frequenze sonore (bassi vs acuti).
    - Minigioco di "caos" (implementazione di dadi/statistica).
    - Risoluzione creativa dei problemi (usare le piante per aggirare i laser).
4.  **Audio Dinamico:** Cambio di tracce musicali in base allo stato della battaglia (rilassato, tensione, battaglia, vittoria).

---

## Roadmap: scenari e idee future

Di seguito sono elencati i possibili scenari aggiuntivi per espandere la narrativa dopo la prima vittoria nella serra.

### Scenario 1: silenzio nella piazza (missione stealth)

- **Concetto:** Elara e Kip devono infiltrarsi nella "Piazza dell'Efficienza" per piantare semi sonici nel cemento.
- **Meccanica di gioco:** Introduzione di una variabile `noise_level`. Ogni scelta "rumorosa" (correre, discutere) aumenta il livello. Se supera una certa soglia, i sensori di Arthur scattano.
- **Obiettivo:** Raggiungere il centro della piazza senza farsi scoprire.

### Scenario 2: Il dilemma ibrido (scelta morale)

- **Concetto:** Kip recupera i resti del drone di Arthur e propone di usare la sua tecnologia (il nucleo soppressore) per potenziare l'equipaggiamento della serra.
- **Conflitto:** Elara deve decidere se mantenere la purezza naturale (più difficile, ma coerente) o accettare un ibrido tecnologico (più potente, ma eticamente grigio).
- **Impatto:** Questa scelta influenzerà il finale (finale purista vs finale tecno-verde).

### Scenario 3: Pesce fuor d'acqua (character bonding)

- **Concetto:** A causa di un blackout cittadino o una tempesta solare, Arthur rimane intrappolato all'interno della serra senza i suoi gadget.
- **Svolgimento:** Costretto a interagire con il fango, gli insetti e l'aria "troppo ricca", Arthur mostra le sue vulnerabilità. Elara deve guidarlo verso l'uscita.
- **Obiettivo:** Umanizzare il villain e rivelare il suo trauma passato legato al disordine.

### Scenario 4: La planimetria perduta (investigazione)

- **Concetto:** Kip scopre vecchie mappe che suggeriscono la presenza di una falda acquifera antica sotto la serra, il vero motivo per cui la Città vuole cementificare l'area.
- **Meccanica:** Una scena "point-and-click" (usando Imagebuttons di Ren'Py) dove il giocatore deve esaminare documenti e trovare indizi nascosti nel laboratorio.

### Scenario 5: Il direttore d'orchestra (boss fight finale)

- **Concetto:** Arthur ritorna con un enorme mech da costruzione ("Il compositore").
- **Battaglia:** Arthur "dirige" i martelli pneumatici a ritmo.
- **Meccanica:** Quick time events (QTE) o scelte a tempo. Il giocatore deve scegliere la contro-melodia (jazz, classica, rock) per rompere il ritmo di demolizione del mech.

---
