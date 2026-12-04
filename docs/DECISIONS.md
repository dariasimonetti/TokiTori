# Toki Tori AI — Registro delle decisioni progettuali

**Versione:** 1.1 — 4 dicembre 2026  
**Ambito:** Fase 1, sottofase 1.1 — Definizione delle regole del gioco  
**Stato:** scelte progettuali consolidate; implementazione e validazione da effettuare.

## Scopo e convenzioni

Questo registro conserva le scelte, le motivazioni e le revisioni emerse durante la progettazione. La specifica operativa di riferimento è `GAME_RULES.md` (commit `38757cf`). Gli identificativi ENV sono stabili. Le motivazioni sintetizzano la discussione progettuale, non risultati sperimentali. Le decisioni superate non devono essere implementate. Le alternative indicate per gruppi di decisioni non implicano che ogni alternativa sia stata discussa separatamente per ogni ID.

Fonti: appunti di progettazione, trascrizione della chiamata con Andrea del 30 novembre 2026, `GAME_RULES.md` v1.0. La traccia originale del professore è stata consultata per la redazione di `REQUIREMENTS.md`. Andrea ha consentito una simulazione semplificata a griglia e il riuso; ha escluso il teletrasporto e suggerito il congelamento temporaneo come possibilità. Le regole di dettaglio qui registrate sono scelte del progetto, non prescrizioni del tutor, salvo indicazione esplicita.

Legenda: **Attiva** = scelta vigente; **Revisionata** = scelta vigente che sostituisce una formulazione precedente; **Superata** = scelta storica non applicabile.

## 1. Griglia, movimento e fisica

Alternative valutate: riproduzione fedele con fisica continua, vista dall'alto, salto libero, caduta distribuita su più passi. Ho scartato queste alternative per concentrare lo studio sulla pianificazione e contenere la complessità delle transizioni.

| ID | Stato | Scelta vigente | Motivazione |
|---|---|---|---|
| ENV-001 | Attiva | Ambiente 2D a griglia discreta. | Semplificare simulazione e rappresentazione; coerente con Andrea. |
| ENV-002 | Attiva | Vista laterale. | Conservare verticalità, scale e dislivelli. |
| ENV-003 | Attiva | Fisica discreta senza motore fisico. | Determinismo e controllo delle transizioni. |
| ENV-004 | Attiva | Superamento automatico dei gradini; niente salto libero. | Mantenere mobilità senza azioni e traiettorie aggiuntive. |
| ENV-005 | Attiva | Caduta immediata nella stessa transizione. | Evitare stati intermedi di caduta e timer fisici. |
| ENV-006 | Attiva | Scale: salita/discesa di una cella, sospensione della gravità, sosta e uscita laterale. | Consentire percorsi verticali controllabili. |
| ENV-007 | Attiva | Terreno e piattaforme solidi, non attraversabili. | Regole uniformi di collisione e appoggio. |
| ENV-008 | Attiva | Gradino di una cella: personaggio sostenuto o su scala, ostacolo adiacente e spazio libero sopra entrambi. | Evitare attraversamenti di soffitti e salti arbitrari. |
| ENV-009 | Attiva | Coordinate intere (x,y), origine in alto a sinistra, x a destra, y in basso; personaggio di una cella. | Coerenza con griglie e indicizzazione [y,x]. |
| ENV-010 | Attiva | Separazione logica tra terreno, oggetti, entità dinamiche e strutture costruite. | Conservare sovrapposizioni significative e modularità. |
| ENV-011 | Attiva | Movimento non valido: posizione invariata, tempo avanza. | Rendere uniformi i tentativi; separare validità e reward. |
| ENV-012 | Attiva | La scala interrompe la caduta entrando nella sua cella. | Integrare verticalità e gravità senza azioni speciali. |

## 2. Uova, ponti e inventario

Alternative considerate: raccolta esplicita, ponti di più celle o a lunghezza adattiva, recupero dei materiali, risorsa condivisa e rifornimenti durante il livello. Ho preferito effetti unitari e risorse finite per rendere interpretabili le conseguenze delle scelte.

| ID | Stato | Scelta vigente | Motivazione |
|---|---|---|---|
| ENV-013 | Attiva | Raccolta automatica nelle celle attraversate, anche durante cadute e gradini. | Evitare un'azione COLLECT e conservare gli eventi di percorso. |
| ENV-014 | Attiva | Uova rimosse fino al reset. | Rappresentare il progresso senza duplicazioni. |
| ENV-015 | Attiva | Ponti solidi separati dal terreno naturale. | Rendere esplicite le modifiche della mappa. |
| ENV-016 | Attiva | Una cella di ponte per utilizzo. | Controllo granulare e costo prevedibile. |
| ENV-017 | Attiva | Ponti permanenti, materiale non recuperabile. | Introdurre conseguenze irreversibili. |
| ENV-018 | Attiva | Costruzione da appoggio; verifica del bersaglio, della cella soprastante e dell'inventario secondo GAME_RULES. | Evitare sovrapposizioni e costruzioni fisicamente incoerenti. |
| ENV-019 | Attiva | BUILD_BRIDGE_LEFT e BUILD_BRIDGE_RIGHT distinti. | Controllo diretto senza orientamento. |
| ENV-020 | Attiva | Costruzione non valida: nessun consumo, tempo avanza. | Separare fallimento operativo e consumo. |
| ENV-021 | Attiva | Costruire non sposta il personaggio. | Separare modifica della mappa e movimento. |
| ENV-022 | Attiva | Contatori indipendenti per strumenti. | Bilanciare separatamente le risorse. |
| ENV-023 | Attiva | Inventario iniziale definito dal livello e ripristinato al reset; nessun rifornimento. | Pianificazione con budget finito. |
| ENV-024 | Attiva | Un utilizzo valido consuma un'unità; contatori non negativi. | Costi semplici e invarianti verificabili. |

## 3. Nemici, congelamento e azioni

| ID | Stato | Scelta vigente o storica | Motivazione |
|---|---|---|---|
| ENV-025 | Attiva | Pattugliamento orizzontale deterministico. | Introdurre tempo e prevedibilità senza inseguimento o casualità. |
| ENV-026 | Attiva | Frequenza configurabile; default proposto ogni due passi. | Regolare difficoltà senza cambiare algoritmo. |
| ENV-027 | Attiva | Contatto con nemico attivo: sconfitta immediata. | Evitare vite sacrificabili, respawn e regole di danno aggiuntive. |
| ENV-028 | Revisionata | Congelamento permanente fino al reset. | Eliminare riattivazione e timer; introdurre scelte irreversibili. |
| ENV-029 | Revisionata | Nemico congelato solido, innocuo, non attraversabile, utilizzabile come gradino. | Modificare la raggiungibilità e riutilizzare le regole dei solidi. |
| ENV-030 | Revisionata | Raggio orizzontale senza limite fisso, fino al primo nemico, solido o confine. | Semplificare i parametri, conservare visibilità e scelta del bersaglio. |
| ENV-031 | Revisionata | Nessun parametro di portata o durata. | Coerenza con raggio illimitato e congelamento permanente. |
| ENV-032 | Attiva | Consumo solo se il congelamento riesce; niente ricongelamento. | Evitare consumo per tentativi inefficaci. |
| ENV-033 | Superata | Storicamente: riattivazione a scadenza, fatale in caso di contatto. | Non applicabile dopo ENV-028 revisionata. |
| ENV-034 | Attiva | FREEZE_LEFT e FREEZE_RIGHT distinti. | Uso diretto in entrambe le direzioni. |
| ENV-035 | Attiva | Action space uniforme di nove azioni per tutti i livelli. | Evitare variazioni della dimensione di output della policy. |
| ENV-036 | Attiva | Nessun orientamento del personaggio. | Evitare rotazioni aggiuntive e dipendenza degli strumenti dalla direzione precedente. |

### Evoluzione delle scelte

- Pattugliamento: preferito ai nemici statici, casuali o inseguitori per bilanciare interesse temporale e semplicità.
- Collisione: valutati punti vita, respawn e ostacoli dinamici non fatali; confermata sconfitta immediata.
- Orientamento: valutate sette azioni con rotazione implicita e otto con TURN; mantenute nove azioni direzionali, evitando il problema di girarsi sul bordo di una piattaforma.
- Congelamento: inizialmente temporaneo e attraversabile, con portata proposta di tre celle e durata di cinque passi. Successivamente eliminata la portata fissa, poi scelta la trasformazione permanente in solido. Valutate anche le combinazioni temporaneo-solido e permanente-attraversabile. La scelta finale favorisce rompicapi spaziali e semplifica i timer. La fedeltà all'originale è stata una motivazione discussa, ma la relativa verifica documentale non è certificata qui. Il tutor ha suggerito il temporaneo come possibilità: la variante permanente resta da presentargli.

## 4. Tempo, transizioni ed esiti

| ID | Stato | Scelta vigente o storica | Motivazione |
|---|---|---|---|
| ENV-037 | Attiva | Engine discreto comune; WAIT automatico nella modalità manuale, selezionato dalla policy nel training senza attese reali. | Gioco manuale dinamico, training accelerabile e indipendente dalla latenza dello SLM. |
| ENV-038 | Attiva | Un passo per ogni azione, anche non valida; caduta nella stessa transizione. | Durata uniforme delle azioni primitive. |
| ENV-039 | Attiva | Movimenti simultanei con precedenza logica degli strumenti e risoluzione esplicita delle collisioni. | Consentire movimenti coordinati senza vantaggi arbitrari di ordine sequenziale. |
| ENV-040 | Attiva | Controllo di collisioni e uova lungo le traiettorie; collisione fatale prioritaria nella stessa cella. | Evitare attraversamenti fatali premiati come raccolte. |
| ENV-041 | Superata | Storicamente: passo di attivazione escluso dalla durata; N azioni successive prima della riattivazione. | Non esiste più un timer di congelamento. |
| ENV-042 | Revisionata | Pattugliamento interrotto definitivamente dal congelamento. | Coerenza con il blocco permanente. |
| ENV-043 | Attiva | Vittoria dopo raccolta di tutte le uova e sopravvivenza fino al termine del passo. | Obiettivo unico senza uscita aggiuntiva. |
| ENV-044 | Attiva | Sconfitta prevalente sulla raccolta dell'ultimo uovo. | Esito univoco a fine transizione. |
| ENV-045 | Attiva | Nessun danno da altezza di caduta, se si atterra nella mappa. | La caduta è già una scelta spaziale potenzialmente irreversibile. |
| ENV-046 | Attiva | Confini laterali e superiore non attraversabili; caduta oltre il bordo inferiore fatale. | Gestire i limiti senza nuove categorie di pericoli. |
| ENV-047 | Attiva | Nessun rilevamento automatico dei deadlock durante la partita. | Non inserire un risolutore implicito nell'environment comune. |
| ENV-048 | Attiva | Verifica offline separata della risolvibilità delle mappe. | Validare i livelli senza fornire aiuti strategici durante l'episodio. |
| ENV-049 | Attiva | Limite massimo di passi configurabile per livello; valori da definire. | Evitare episodi indefiniti. |
| ENV-050 | Attiva | Esito naturale: terminated; limite esterno senza esito naturale: truncated. | Distinguere terminazione del gioco e interruzione esterna. |

Alternative valutate: tempo legato all'orologio reale anche in training, modalità esclusivamente a turni, durate variabili delle azioni, aggiornamento sequenziale (personaggio o nemici prima), rilevamento parziale o completo dei deadlock in partita. Le alternative non sono state valutate tramite benchmark; sono state scartate per le motivazioni progettuali sopra riportate.

## 5. Revisioni finali e casi limite

| ID | Stato | Scelta vigente | Motivazione |
|---|---|---|---|
| ENV-051 | Attiva | Il nemico congelato interrompe il raggio senza consumo. | Conservare la regola del primo ostacolo. |
| ENV-052 | Attiva | Ghiaccio nella stessa cella del nemico al congelamento; stesse regole di appoggio e collisione dei solidi. | Riutilizzare la fisica discreta senza movimento dei blocchi. |
| ENV-053 | Attiva | Engine Python personalizzato; Gymnasium, NumPy e Pygame; MiniGrid e VGDL come riferimenti, non dipendenze. | Controllo completo delle regole e comprensibilità; nessun benchmark di framework eseguito. |
| ENV-054 | Attiva | Cadute e gradini: controllo conservativo delle posizioni iniziali dei nemici attivi nelle celle attraversate, oltre alle collisioni finali. | Evitare ambiguità sulle traiettorie multiple senza fisica continua. |
| ENV-055 | Attiva | Nemici invertono direzione davanti a solidi, ponti e ghiaccio; movimento opposto se consentito, altrimenti sosta. | Mantenere pattugliamento coerente con la mappa modificata. |
| ENV-056 | Attiva | Nessuna sovrapposizione o scambio tra nemici attivi; in conflitto restano fermi e invertono direzione. | Occupazione univoca e bersagli non ambigui. |
| ENV-057 | Attiva | Accesso laterale o verticale giustificato dalla scala; uscita superiore verso cella libera e stabile. | Consentire accessi intuitivi senza movimento verticale libero. |
| ENV-058 | Attiva | Congelare un nemico sopra un uovo è consentito; l'uovo resta intrappolato, non raccolto né distrutto. | Distinguere validità operativa da convenienza strategica. |

## 6. Stato del registro e aspetti da formalizzare

58 identificativi: 51 attivi senza revisione, 5 revisionati e 2 superati. Nessuna scelta di questa lista è in attesa di approvazione dell'autrice, ma restano dettagli aperti:

- Ordine esatto delle celle attraversate nei gradini, accesso/uscita verticale dalle scale, conflitti tra più nemici a cascata, vincoli di pattugliamento e occupazione delle scale.
- Strutture dati, formato e dimensioni delle mappe, osservazioni, reward, action masking, seed, timeout numerici, test e algoritmo di verifica offline.
- Numerazione delle nove azioni ancora preliminare; nessuna scelta definitiva sulle classi o sui moduli Python.
- VGDL/ASCII: Andrea lo ha suggerito come possibile rappresentazione testuale per lo SLM (trascrizione, righe 85–99), non come motore obbligatorio. Confronto con testo, JSON e grafo rinviato alla fase SLM.
- Verificare la traccia originale del professore, presentare la variante del congelamento permanente al tutor e chiarire il subgoal durante il testing.

## 7. Manutenzione

Per ogni nuova decisione registrare ID, data, scelta, motivazione, alternative, stato e fonte; in caso di revisione conservare la formulazione precedente e aggiornare GAME_RULES.md quando cambia una regola operativa. Non riutilizzare gli ID superati. Distinguere sempre ipotesi e risultati sperimentali.
