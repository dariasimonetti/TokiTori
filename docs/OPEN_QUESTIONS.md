# Toki Tori AI — Questioni aperte

Versione 1.1 — 4 dicembre 2026

## 1. Scopo

Registro delle questioni ancora da risolvere. Non modifica le decisioni approvate in `GAME_RULES.md` e `DECISIONS.md`. Le scadenze indicate sono milestone, non date concordate. Tutte le voci seguenti sono aperte; le ipotesi sono da valutare, non decisioni definitive.

## 2. Questioni da discutere con Andrea

### OQ-001 — Subgoal durante il testing (priorità alta)

- Fonte: traccia del professore, integrazione gerarchica; chiamata del 30 novembre 2026.
- Problema: se la policy apprende π(a|s,g), non è possibile rimuovere semplicemente g durante il testing. Nella chiamata è stato interpretato che durante l'inferenza si utilizzi soltanto PPO.
- Domanda: «Durante il test delle configurazioni gerarchiche dobbiamo continuare a generare subgoal? Se lo SLM non interviene, chi fornisce il subgoal alla policy? Oppure è richiesta una policy autonoma dopo l'addestramento?»
- Impatto: architettura, protocollo di valutazione e interpretazione delle metriche SLM.
- Risoluzione: chiedere in Fase 2, comunque prima della Fase 4. Non blocca lo sviluppo dell'engine.

### OQ-002 — Congelamento permanente e solido (priorità media)

- Fonte: traccia, descrizione del gioco; trascrizione Andrea, riga 43; ENV-028–032, 042, 051–052, 058.
- Scelta interna: il nemico diventa un blocco permanente, utilizzabile come gradino, senza timer. Questo permette scelte spaziali irreversibili e semplifica le transizioni.
- Domanda: «Va bene utilizzare il congelamento permanente e solido invece di quello temporaneo menzionato nella traccia?»
- Risoluzione: mostrare la meccanica nella demo della Fase 2. La scelta è approvata internamente, non ancora dal tutor.

### OQ-003 — Penalità per azioni che rendono irrisolvibile il livello (priorità alta)

- Fonte: traccia, gestione delle ricompense e penalità; ENV-047–048; REQUIREMENTS.md.
- Problema: la traccia richiede una penalità per azioni che rendono impossibile completare il livello; l'engine non deve riconoscere automaticamente i deadlock durante la partita. Il verificatore offline delle mappe non soddisfa da solo questo requisito.
- Alternative da valutare: rilevazione di condizioni irreversibili certe nel reward (es. uovo intrappolato nel ghiaccio); verificatore separato dello stato corrente, con costo e copertura esplicitati; semplificazione concordata con Andrea. Un timeout o una penalità generica non equivalgono necessariamente a una penalità specifica per deadlock.
- Domanda: «È sufficiente penalizzare i casi irreversibili riconoscibili oppure occorre un controllo generale di risolvibilità durante ogni episodio?»
- Risoluzione: progettazione concettuale 1.2, implementazione reward 1.6, confronto con Andrea in Fase 2. Mantenere condizioni comuni ai quattro agenti; non attribuire al solo agente con replanning un vantaggio nascosto nel reward.

## 3. Formalizzazione e sviluppo dell'ambiente

| ID | Questione | Risultato atteso | Quando |
|---|---|---|---|
| OQ-004 | Stato e proprietà di Markov | Definire terreno, entità, uova, inventario, direzioni e timer dei nemici, contatori rilevanti e condizioni terminali; separare stato da osservazione. | 1.2 |
| OQ-005 | Azioni e codifica | Confermare ID numerici delle nove azioni, semantica delle azioni non valide e scelta sull'eventuale action masking, senza cambiare le regole approvate implicitamente. | 1.2 |
| OQ-006 | Transizioni simultanee | Definire algoritmo deterministico per conflitti a cascata tra nemici, collisioni lungo traiettorie multiple, ordine di raccolta e arresto in caso di sconfitta. | 1.2; test 1.3–1.4 |
| OQ-007 | Scale e pattugliamento | Precisare uscita superiore stabile, eventuale occupazione di scale da nemici, condizioni di appoggio e validità degli intervalli di pattuglia. | 1.2 |
| OQ-008 | Observation space | Scegliere rappresentazione numerica, shape, dtype e codifica delle sovrapposizioni; gestire dimensioni diverse delle mappe e informazione temporale. | 1.2–1.5 |
| OQ-009 | Reward | Definire termini, valori, eventuale shaping, penalità e trattamento di timeout e azioni non valide; distinguere reward comune da eventuale guida ai subgoal. Collegata a OQ-003. | 1.2 e 1.6 |
| OQ-010 | Formato livelli e reset | Definire schema, dimensioni, validazione, configurazione inventario e nemici, seed e ripristino completo dello stato. | 1.2–1.3 |
| OQ-011 | Architettura software | Stabilire responsabilità e interfacce di engine, loader, stato, Gymnasium, reward e renderer; evitare dipendenze circolari. | 1.2 |
| OQ-012 | Limiti e ritmo | Scegliere max_steps per livello, tick manuale e frequenze di pattugliamento; il training resta senza attese reali. | 1.2, 1.7–1.8 |
| OQ-013 | Risolvibilità offline | Selezionare algoritmo, rappresentazione dello stato di ricerca e limiti computazionali; verificare almeno una soluzione per ogni mappa. | 1.8–1.9 |
| OQ-014 | Livelli e generalizzazione | Progettare Easy, Medium, Hard e varianti di test; fissare separazione train/test, difficoltà e condizioni di valutazione. | 1.8 |
| OQ-015 | Verifiche tecniche | Controllare riproducibilità delle dipendenze, interprete VS Code se non già verificato, test unitari, reset/step, rendering headless e compatibilità Gymnasium/SB3. | 1.2–1.9 |

## 4. Questioni delle fasi successive

| ID | Questione | Risultato atteso | Quando |
|---|---|---|---|
| OQ-016 | Protocollo di training | Budget di interazioni, seed, iperparametri, checkpoint, criteri di arresto e baseline comparabile; nessun valore definitivo ancora stabilito. | Fase 3, prima del training |
| OQ-017 | Subgoal e planner euristico | Categorie, parametri, codifica numerica, raggiungimento, durata, gestione dei fallimenti e strategia euristica. Risolvere prima OQ-001. | Fase 4 |
| OQ-018 | Selezione SLM | Confrontare indicativamente due modelli preaddestrati, compatibilità con RTX 3060 Laptop 6 GB, latenza e memoria; scegliere un modello senza fine-tuning. | Fase 5 |
| OQ-019 | Rappresentazione SLM | Confrontare ASCII ispirato a VGDL con descrizione testuale ed eventuale JSON/grafo; includere metadata per inventario, sovrapposizioni e dinamica. VGDL non è una dipendenza obbligatoria. | Fase 5 |
| OQ-020 | Output SLM | Definire schema strutturato, parsing, eventuale decoding vincolato, temperatura, gestione di output malformati e distinzione tra validità sintattica e strategica. | Fasi 5–6 |
| OQ-021 | Interrogazioni e replanning | Definire eventi di chiamata, timeout, controlli di raggiungibilità, obiettivi obsoleti, correzioni e misura dei costi. | Fasi 6–7 |
| OQ-022 | Valutazione comparativa | Definire metriche operative, trattamento dei fallimenti, budget comuni, livelli noti e nuovi, seed, tempi e costo computazionale. Valutare le quattro configurazioni senza assumere vantaggi dello SLM. | Prima del training per il protocollo; Fase 8 per l'analisi |
| OQ-023 | Consegna | Confermare modalità di consegna, eventuale scadenza, condivisione repository e formato relazione/presentazione con il tutor. | Fasi 2 e 9 |

## 5. Gestione delle risoluzioni

Per ogni voce aggiornata conservare ID, data, stato (aperta / in analisi / risolta / superata), risposta o decisione, motivazione, evidenza e riferimenti ai file interessati. Se una risposta modifica una regola approvata, aggiornare anche GAME_RULES.md e DECISIONS.md. Se modifica la pianificazione, aggiornare ROADMAP.md. Registrare la risoluzione nel diario.

## 6. Fonti

- Traccia originale `ProgettoIA-Toki-Tori.pdf`, in particolare ricompense, integrazione gerarchica e valutazione sperimentale.
- Trascrizione della chiamata con Andrea del 30 novembre 2026 (passaggi su congelamento, rappresentazione ASCII/VGDL e testing).
- `GAME_RULES.md`, `DECISIONS.md`, `REQUIREMENTS.md`, `ROADMAP.md`, `DEVELOPMENT_LOG.md`.

Le questioni tecniche sono una ricognizione progettuale interna, non nuovi requisiti del professore. Nessun test o chiarimento del tutor è dichiarato concluso senza evidenza.
