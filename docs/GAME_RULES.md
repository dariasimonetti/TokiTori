# Toki Tori AI — Regole del gioco

Versione 1.1 — 4 dicembre 2026  
Stato: specifica progettuale definita; implementazione e validazione ancora da effettuare. Revisione del tutor prevista in Fase 2.

## 1. Scopo e fonti

Ambiente puzzle-platformer 2D semplificato, comune a PPO Baseline, PPO + planner euristico, PPO + SLM e PPO + SLM + validazione/replanning. L'engine applica le regole, non sceglie subgoal, non risolve il rompicapo e non determina direttamente le ricompense.

Riferimenti: traccia del professore `ProgettoIA-Toki-Tori.pdf`, chiamata con Andrea del 30 novembre 2026 (trascrizione originale, passaggi su ambiente a griglia, meccaniche e VGDL), decisioni ENV-001–ENV-058 della Fase 1. Andrea ha autorizzato la semplificazione grafica, suggerito il congelamento temporaneo come possibilità ed escluso il teletrasporto. Il congelamento permanente e solido è una scelta progettuale, non ancora approvata dal tutor. VGDL/ASCII è un suggerimento per l'input dello SLM, non un vincolo sul motore.

## 2. Mappa e stato

- Griglia discreta laterale, senza fisica continua (ENV-001–003). Coordinate intere `(x,y)`, origine in alto a sinistra, x verso destra, y verso il basso. Personaggio di una cella (ENV-009).
- Terreno statico (celle vuote, blocchi solidi, scale), oggetti raccoglibili, entità dinamiche e strutture costruite sono separati logicamente (ENV-010). I blocchi solidi non sono attraversabili e offrono appoggio dall'alto (ENV-007).
- Confini laterali e superiore non attraversabili; uscita dal confine inferiore per caduta fatale (ENV-046).
- Dimensioni, formato dei livelli e strutture dati definitive da formalizzare in Fase 1.2. L'engine mantiene uno stato strutturato, indipendente dalle osservazioni numeriche PPO, dalla rappresentazione SLM e dal renderer.

## 3. Azioni primitive

Nove azioni comuni a tutti i livelli (ENV-019, 034–036). Nessun orientamento del personaggio, nessuna azione JUMP, TURN o COLLECT. La numerazione qui riportata è preliminare.

| ID | Azione | Effetto |
|---|---|---|
| 0 | MOVE_LEFT | Movimento a sinistra |
| 1 | MOVE_RIGHT | Movimento a destra |
| 2 | CLIMB_UP | Salita su scala |
| 3 | CLIMB_DOWN | Discesa su scala |
| 4 | WAIT | Attesa |
| 5 | BUILD_BRIDGE_LEFT | Costruzione a sinistra |
| 6 | BUILD_BRIDGE_RIGHT | Costruzione a destra |
| 7 | FREEZE_LEFT | Congelamento a sinistra |
| 8 | FREEZE_RIGHT | Congelamento a destra |

Un tentativo non valido non produce lo spostamento o l'effetto dello strumento, ma consuma un passo; i nemici continuano ad aggiornarsi (ENV-011, 020, 024, 038). Le penalità non sono ancora definite.

## 4. Movimento, scale e gravità

- Movimento orizzontale di una cella. Nessun salto libero. Se il personaggio è sostenuto o su una scala e la cella adiacente è solida, può salire automaticamente di una cella se la cella sopra l'ostacolo e quella sopra il personaggio sono libere da solidi. Un solo gradino per azione (ENV-004, 008).
- Caduta immediata fino al primo appoggio, scala oppure uscita inferiore. Nessun danno da altezza; tutte le celle percorse vengono controllate. La scala arresta automaticamente la caduta (ENV-005, 012, 040, 045).
- Le scale sospendono la gravità. Salita/discesa di una cella per azione, possibilità di fermarsi e uscire lateralmente; ingresso laterale o verticale quando giustificato dalla presenza della scala. Uscita superiore verso una cella libera e stabile (ENV-006, 057). L'uscita laterale senza appoggio provoca caduta.
- Da precisare nella formalizzazione: condizioni esatte di accesso/uscita verticale alle estremità e ordine delle celle percorse durante un gradino.

## 5. Uova

Raccolta automatica entrando nella cella, anche durante una traiettoria di caduta o gradino; più uova possono essere raccolte nello stesso passo. Le uova raccolte vengono rimosse e ricompaiono solo al reset (ENV-013, 014, 040). Una collisione fatale ha precedenza sulla raccolta nella stessa cella. Un uovo intrappolato in un blocco di ghiaccio rimane nello stato, non viene distrutto né raccolto (ENV-058).

## 6. Ponti e inventario

- Un utilizzo costruisce una cella solida permanente separata dal terreno (ENV-015–017). Il materiale non è recuperabile.
- Da posizione `(x,y)`, il bersaglio è `(x-1,y+1)` o `(x+1,y+1)`. Costruzione consentita da una superficie di appoggio con materiale disponibile, bersaglio interno alla mappa e privo di terreno, scale, ponti, ghiaccio, uova ed entità. La cella sopra il ponte non deve contenere solidi (ENV-018).
- Costruzione e movimento sono azioni distinte. Un tentativo non valido non consuma materiale (ENV-019–021).
- Contatori indipendenti per ponti e congelamenti, interi non negativi; configurati dal livello, ripristinati al reset. Un utilizzo riuscito consuma una unità; nessun rifornimento (ENV-022–024).

## 7. Nemici e congelamento

- Nemici attivi: pattugliamento orizzontale deterministico, intervallo, direzione e frequenza configurabili; valore iniziale proposto un movimento ogni due passi. Non usano scale, non superano gradini (ENV-025, 026).
- Davanti a un limite del percorso o a un ostacolo solido (anche ponte o ghiaccio), invertono direzione e si muovono nella direzione opposta se consentito, altrimenti restano fermi (ENV-055).
- Nessuna sovrapposizione o scambio di posizione tra nemici attivi. In caso di conflitto restano fermi e invertono direzione (ENV-056). La risoluzione di conflitti multipli a cascata va formalizzata.
- Contatto con nemico attivo fatale (ENV-027).
- Freeze-o-matic: raggio orizzontale nella direzione scelta, senza limite fisso; valutato sullo stato iniziale. Si ferma al primo nemico, solido o confine. Attraversa celle vuote, uova e scale. Se colpisce un nemico attivo, lo congela prima del suo movimento e consuma una risorsa. Se incontra ghiaccio o non colpisce alcun nemico attivo, nessun consumo (ENV-030, 032, 034, 051).
- Il congelamento è permanente fino al reset. Il nemico diventa un blocco solido, innocuo, non attraversabile, utilizzabile come appoggio o gradino, nella stessa posizione. Il pattugliamento cessa definitivamente (ENV-028, 029, 042, 052). Non esistono contatori di durata, scongelamento o portata (ENV-031; ENV-033 e 041 superate).

## 8. Tempo e transizioni

Un unico engine discreto: ogni azione valida o non valida consuma un passo. La modalità manuale genera WAIT automaticamente a intervalli configurabili in assenza di input; PPO sceglie WAIT esplicitamente, senza attese reali artificiali. Rendering indipendente (ENV-037, 038).

Ordine logico approvato (ENV-039, 040, 054):

1. Validare l'azione a partire dallo stato iniziale.
2. Applicare gli strumenti validi prima di calcolare i movimenti; un nemico appena congelato non si muove.
3. Calcolare il percorso del personaggio (inclusa gravità) e le proposte di pattugliamento a partire dallo stesso stato dopo gli strumenti.
4. Risolvere i conflitti e le collisioni: sovrapposizione finale o scambio di posizione tra personaggio e nemico attivo sono fatali. Nei movimenti ordinari seguire un nemico che lascia la cella è consentito se non si verifica altra collisione. Per cadute e gradini, controllo conservativo anche sulle posizioni iniziali dei nemici nelle celle percorse. Le collisioni fatali hanno precedenza sulla raccolta nella stessa cella.
5. Aggiornare stato, timer di pattugliamento, inventario ed eventi; contabilizzare il passo anche in caso di esito terminale.
6. Verificare esito terminale e limite esterno di passi.

I dettagli della risoluzione simultanea (ordine degli eventi nelle traiettorie multiple e nei conflitti multipli) richiedono formalizzazione e test dedicati. Nessun timer di scongelamento.

## 9. Esiti e reset

- Vittoria: tutte le uova raccolte e sopravvivenza fino al termine della transizione; nessuna uscita richiesta (ENV-043).
- Sconfitta: collisione fatale con un nemico attivo o caduta fuori dal confine inferiore. La sconfitta prevale sulla vittoria nello stesso passo (ENV-044–046).
- Deadlock: nessun riconoscimento automatico durante la partita. Verificatore offline separato per la risolvibilità delle mappe (ENV-047, 048).
- Limite massimo di passi configurabile per livello, valori ancora da stabilire (ENV-049). Esito naturale: `terminated=True`, `truncated=False`; timeout senza esito naturale: `terminated=False`, `truncated=True`; altrimenti entrambi False (ENV-050).
- Reset: ripristino configurazione iniziale, posizione, uova, inventario, nemici, timer di pattugliamento e contatore passi; rimozione dei ponti e del ghiaccio creati durante l'episodio.

## 10. Implementazione e livelli

Game Engine Python personalizzato, separato da Gymnasium, reward e Pygame. NumPy ove utile; MiniGrid e VGDL come riferimenti senza introdurre nuove dipendenze (ENV-053). Rendering semplice, esecuzione headless e modalità manuale. Tre livelli di training (Easy senza nemici, Medium con nemici, Hard con scelte irreversibili e risorse limitate), varianti di test separate. Nessun teletrasporto. Mappe ancora da progettare e verificare.

## 11. Questioni ancora aperte

- Formalizzazione completa delle transizioni, incluse collisioni multiple, occupazione di scale da nemici e casi limite del congelamento; vincoli di validità delle mappe e del pattugliamento (superficie continua, assenza di sovrapposizioni iniziali).
- Dimensioni e formato delle mappe, observation space, codifica dello stato, reward, seed, valori dei timeout, algoritmo del verificatore, test e rendering.
- Input SLM: valutare ASCII ispirato a VGDL, testo, JSON o grafo nelle fasi successive; una mappa ASCII singola può perdere informazioni su elementi sovrapposti, quindi potrebbe servire metadata aggiuntivo.
- Chiarire con Andrea il congelamento permanente e la gestione del subgoal al testing; verificare direttamente la traccia del professore.

Queste questioni non sono nuove decisioni approvate. Nessuna implementazione, mappa o compatibilità runtime è certificata da questo documento.
