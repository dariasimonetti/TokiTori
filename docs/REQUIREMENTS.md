# Toki Tori AI — Requisiti del progetto

**Versione:** 1.1 — 4 dicembre 2026  
**Progetto:** Applicazione del Hierarchical RL con SLM al gioco Toki Tori  
**Stato:** requisiti consolidati; implementazione e verifica sperimentale ancora da effettuare.

## 1. Scopo e fonti

Sviluppare e valutare un agente gerarchico per una simulazione semplificata di Toki Tori, separando pianificazione strategica e controllo operativo.

Fonti di riferimento:
- **P:** traccia del professore `ProgettoIA-Toki-Tori.pdf`, sezioni Obiettivi, Metodologia di implementazione, Risultati e Risorse.
- **T:** trascrizione della chiamata con Andrea del 30 novembre 2026, conservata tra i materiali di progetto (in particolare discussioni sulle meccaniche e sulla rappresentazione per lo SLM).
- **D:** decisioni progettuali approvate, documentate in `DECISIONS.md` e `GAME_RULES.md`.

Gli identificativi REQ-P indicano requisiti della traccia; REQ-T indicano chiarimenti, indicazioni o suggerimenti del tutor; REQ-D indicano scelte interne del progetto. Le indicazioni facoltative non costituiscono obblighi. I criteri di verifica sono proposti dal progetto, non soglie imposte dal professore.

## 2. Requisiti della traccia

| ID | Requisito | Criterio di verifica previsto |
|---|---|---|
| REQ-P01 | Simulare livelli semplificati di Toki Tori con personaggio, uova, piattaforme, ostacoli, strumenti limitati ed eventuali nemici. | Ambiente funzionante, livelli giocabili e test delle meccaniche. |
| REQ-P02 | Definire stati e azioni, includendo posizione delle entità e risorse residue. | Specifica formale e test di osservazioni e transizioni. |
| REQ-P03 | Implementare un agente PPO che apprenda a raccogliere tutte le uova e a usare gli strumenti. | Addestramento e valutazione documentati. |
| REQ-P04 | Premiare raccolta delle uova e completamento del livello; penalizzare collisioni, uso errato degli strumenti e azioni che rendono irrisolvibile il livello. | Reward documentato e testato; gestione degli errori strategici da definire. |
| REQ-P05 | Integrare uno SLM come pianificatore strategico, alimentato da una rappresentazione strutturata dello stato con posizione, mappa, uova, nemici e risorse. | Verifica degli input e dei subgoal prodotti. |
| REQ-P06 | Lo SLM genera obiettivi intermedi; non seleziona direttamente azioni primitive né assegna direttamente ricompense. | Separazione delle responsabilità nelle interfacce e nel codice. |
| REQ-P07 | Output del planner strutturato e interpretabile dal sistema, ad esempio JSON. | Parsing e verifica dello schema adottato. |
| REQ-P08 | Integrare i subgoal nell'apprendimento e nelle decisioni di PPO. | Policy condizionata sugli obiettivi secondo l'architettura che sarà formalizzata. |
| REQ-P09 | Verificare raggiungimento, coerenza e ragionevole raggiungibilità dei subgoal. | Test con obiettivi validi, non validi, raggiunti e non più utili. |
| REQ-P10 | Consentire correzione o replanning dopo obiettivi non validi, inaccessibili, scaduti o resi obsoleti da cambiamenti ambientali. | Test di scenari controllati e registrazione degli interventi. |
| REQ-P11 | Definire quando interrogare il planner considerando efficacia e costo computazionale; non è necessario interrogarlo a ogni turno. | Strategia di invocazione documentata e misurata. |
| REQ-P12 | Confrontare almeno le quattro configurazioni sperimentali richieste. | Risultati comparabili per ciascuna configurazione. |
| REQ-P13 | Distinguere configurazioni dei livelli di addestramento e valutazione finale. | Mappe e split documentati, valutazione su livelli non visti. |
| REQ-P14 | Misurare tutte le metriche minime previste dalla traccia. | Tabelle, log e grafici sperimentali. |
| REQ-P15 | Presentare un'analisi critica dei benefici e limiti della pianificazione con SLM, compresi i costi computazionali. | Relazione finale e interpretazione dei risultati. |

### 2.1 Configurazioni sperimentali obbligatorie

1. PPO baseline, senza pianificazione esterna.
2. PPO con planner euristico.
3. PPO con SLM.
4. PPO con SLM, validazione e replanning.

### 2.2 Metriche minime obbligatorie

- Success Rate (percentuale di livelli completati).
- Average Return (ricompensa media).
- Numero medio di mosse per completare un livello.
- Sample Efficiency (efficienza di apprendimento).
- Generalizzazione su livelli non incontrati in addestramento.
- Numero di interventi del modello linguistico.
- Tempo di inferenza e costo computazionale.

Le definizioni operative, il numero di seed, i budget, le modalità di aggregazione e i criteri di confronto saranno definiti prima degli esperimenti. Non sono ancora fissate soglie quantitative di successo.

## 3. Indicazioni del tutor

| ID | Indicazione | Natura |
|---|---|---|
| REQ-T01 | Ambiente 2D a griglia e grafica semplificata, anche quadrati colorati. | Semplificazione consentita. |
| REQ-T02 | Curare le funzionalità essenziali di movimento, verticalità e raccolta, senza riprodurre integralmente il gioco originale. | Indicazione tecnica. |
| REQ-T03 | È possibile riutilizzare codice e asset esistenti, nel rispetto delle licenze. | Possibilità, non obbligo. |
| REQ-T04 | Escludere il teletrasporto. | Chiarimento esplicito dell'ambito. |
| REQ-T05 | Costruire ponti; il congelamento temporaneo dei nemici è una possibile meccanica. | Ponti previsti; congelamento temporaneo suggerito, non imposto esplicitamente. |
| REQ-T06 | Tre livelli a difficoltà crescente (facile, medio, difficile), con varianti per la valutazione. | Indicazione di progettazione sperimentale. |
| REQ-T07 | È consentito usare Stable-Baselines3 per PPO, comprendendo algoritmo e iperparametri. | Indicazione tecnica. |
| REQ-T08 | Utilizzare SLM preaddestrati e prompt engineering, senza addestrare da zero o effettuare fine-tuning; valutare candidati e selezionarne uno adatto. | Indicazione metodologica. |
| REQ-T09 | Valutare mappe ASCII ispirate a VGDL oppure descrizioni testuali per lo SLM; eventualmente rappresentare solo una porzione della mappa. | Suggerimento da sperimentare, non obbligo di usare il framework VGDL. |
| REQ-T10 | Sviluppare prima il planner euristico, poi lo SLM e la validazione. | Indicazione organizzativa. |
| REQ-T11 | Presentare l'ambiente ad Andrea prima dell'addestramento effettivo. | Milestone concordata. |
| REQ-T12 | Preparare una relazione che ricostruisca sviluppo, scelte, difficoltà e risultati, e una presentazione finale (indicativamente 10 minuti). | Indicazione di consegna; dettagli finali da confermare. |
| REQ-T13 | Indicazione relativa all'uso della sola policy PPO in inferenza. | Interpretazione da chiarire: vedere §5. |

Le indicazioni T01, T04, T05 e T09 sono state riscontrate direttamente nei passaggi recuperati della trascrizione (righe iniziali, 41–47 e 85–99). Le altre sintetizzano il riepilogo consolidato della chiamata e vanno ricontrollate sul testo integrale se diventano vincoli decisivi.

## 4. Scelte progettuali interne

| ID | Scelta | Riferimento |
|---|---|---|
| REQ-D01 | Game Engine Python indipendente da agenti e rendering; Gymnasium, NumPy, Pygame, Stable-Baselines3 e Pytest. | ENV-053; roadmap Fase 1. |
| REQ-D02 | Vista laterale, griglia discreta, gravità immediata, gradini automatici e scale; niente salto libero. | ENV-001–012, ENV-057. |
| REQ-D03 | Raccolta automatica, ponti permanenti di una cella e inventari separati senza rifornimenti. | ENV-013–024. |
| REQ-D04 | Pattugliamento deterministico e collisioni fatali; congelamento permanente e solido, direzionale e senza portata fissa. | ENV-025–036, ENV-051–052, ENV-055–056, ENV-058. |
| REQ-D05 | Nove azioni primitive comuni a tutti i livelli; nessun orientamento del personaggio. | ENV-019, ENV-034–036. |
| REQ-D06 | Tempo logico discreto, WAIT automatico nella modalità manuale, nessuna attesa reale durante training; aggiornamento simultaneo con precedenze. | ENV-037–040, ENV-054. |
| REQ-D07 | Vittoria raccogliendo tutte le uova e sopravvivendo alla transizione; timeout esterno distinto dagli esiti terminali. | ENV-043–050. |
| REQ-D08 | Nessun rilevamento automatico dei deadlock nel Game Engine; verifica offline separata della risolvibilità iniziale delle mappe. | ENV-047–048. |
| REQ-D09 | Easy senza nemici; Medium introduce i nemici; Hard introduce scelte strategiche più complesse e vincoli di risorse. | Roadmap Fase 1. |
| REQ-D10 | Addestrare separatamente le quattro configurazioni, usando lo stesso ambiente e protocolli comparabili. | Piano sperimentale consolidato. |
| REQ-D11 | Stato interno strutturato, osservazione numerica PPO, rappresentazione testuale SLM e rendering separati; formato SLM non ancora scelto. | Progettazione architetturale preliminare. |
| REQ-D12 | JSON per l'output dei subgoal come formato di lavoro previsto; categorie, schema, frequenza e codifica numerica ancora da definire. | Piano di integrazione. |

Per le regole operative prevale `GAME_RULES.md`; per motivazioni e revisioni consultare `DECISIONS.md`. Gli intervalli di ID possono comprendere decisioni storiche superate: non vanno reintrodotte.

## 5. Questioni aperte e compatibilità con i requisiti

| Questione | Impatto | Quando risolverla |
|---|---|---|
| Subgoal durante il testing: se PPO è condizionato dal subgoal, chi lo fornisce quando lo SLM non viene interrogato? | REQ-P08, P12–P14, T13. Non eliminare arbitrariamente un input della policy. | Prima della progettazione gerarchica, con Andrea. |
| Congelamento permanente e solido anziché temporaneo. | La traccia descrive il congelamento temporaneo e il tutor lo suggerisce; la scelta interna non è ancora approvata da Andrea. | Revisione dell'ambiente (Fase 2). |
| Penalità per azioni che rendono irrisolvibile il livello senza rilevamento automatico nel Game Engine. | REQ-P04 e REQ-D08. Un semplice timeout non equivale necessariamente alla penalizzazione richiesta. Definire una soluzione separata e coerente per tutti gli agenti, o concordare una semplificazione con il tutor. | Progettazione del reward (Fase 1). |
| Dettagli delle transizioni, rappresentazione dello stato e osservazioni, reward numerico e limiti temporali. | Correttezza e riproducibilità dell'ambiente. | Fasi 1.2–1.6. |
| Risolvibilità delle mappe, split e difficoltà. | REQ-P01, P03, P13. | Fase 1.8–1.9. |
| Scelta dello SLM, formato input e schema dei subgoal. | REQ-P05–P11; vincoli di risorse hardware. | Fasi dedicate al planner. |
| Budget, seed, metriche operative e protocollo di valutazione. | REQ-P12–P15. | Prima dell'addestramento sperimentale. |

## 6. Deliverable e stato corrente

| Deliverable | Stato al 4 dicembre 2026 |
|---|---|
| Ambiente di sviluppo e smoke test preliminari | Fase 0 completata. |
| Specifica delle regole | GAME_RULES.md committato (`38757cf`). |
| Registro delle decisioni | Predisposto; documentazione in consolidamento. |
| Ambiente simulato, renderer e livelli validati | Da implementare. |
| PPO baseline e planner euristico | Da implementare e addestrare. |
| SLM e integrazione gerarchica | Da implementare. |
| Validazione e replanning | Da implementare. |
| Confronto sperimentale e analisi critica | Da svolgere. |
| Relazione e presentazione finale | Da preparare. |

La progettazione delle regole non equivale alla verifica del soddisfacimento dei requisiti. Nessun risultato sperimentale o livello risolto viene dichiarato in questa versione.
