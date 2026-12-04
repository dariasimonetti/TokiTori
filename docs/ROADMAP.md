# Toki Tori AI — Roadmap

**Versione:** 1.1 — 4 dicembre 2026  
**Progetto:** Applicazione del Hierarchical RL con SLM al gioco Toki Tori  
**Stato:** Fase 0 completata; Fase 1 in corso, chiusura documentale della sottofase 1.1.

## 1. Obiettivi e metodo

Realizzare un ambiente semplificato di Toki Tori e confrontare quattro agenti addestrati separatamente: PPO baseline, PPO + planner euristico, PPO + SLM, PPO + SLM + validazione e replanning. Lo SLM produce subgoal strategici, non azioni primitive né ricompense dirette.

La roadmap riprende la pianificazione del 30 novembre 2026 e il dettaglio della Fase 1 definito durante la progettazione. È una pianificazione interna, non un calendario imposto dal tutor. Non sono fissate scadenze arbitrarie. Ogni fase comprende studio, progettazione, implementazione (quando pertinente), verifica e documentazione.

## 2. Milestone generali

| Fase | Obiettivo | Stato al 4/12/2026 | Criterio di completamento |
|---|---|---|---|
| 0 | Configurazione e organizzazione | Completata (2/12/2026) | Ambiente di sviluppo operativo e test preliminari superati |
| 1 | Progettazione e sviluppo dell'environment | In corso | Gioco funzionante, verificato e compatibile con Gymnasium |
| 2 | Revisione con Andrea | Da iniziare | Demo e confronto con il tutor prima del training effettivo; chiarimenti registrati |
| 3 | PPO baseline | Da iniziare | Policy baseline addestrata, checkpoint e metriche riproducibili |
| 4 | Planner euristico e integrazione gerarchica | Da iniziare | Secondo agente addestrato con subgoal euristici |
| 5 | Analisi preliminare degli SLM | Da iniziare | Modello e rappresentazione selezionati con motivazione sperimentale |
| 6 | PPO + SLM | Da iniziare | Terzo agente addestrato con subgoal linguistici |
| 7 | Validazione e replanning | Da iniziare | Quarto agente addestrato con controlli e ripianificazione |
| 8 | Valutazione sperimentale | Da iniziare | Confronto delle quattro configurazioni e analisi critica |
| 9 | Consegna finale | Da iniziare | Report, repository e presentazione pronti |

Milestone completate: 1/10. Il conteggio indica il completamento delle fasi, non una stima del lavoro residuo.

## 3. Fase 0 — Configurazione e organizzazione

Completata il 2 dicembre 2026. Windows, Python 3.11.18, ambiente Conda `toki-tori-ai`, VS Code, Git, dipendenze iniziali e struttura del repository. Hardware: i7-12700H, 16 GB RAM, RTX 3060 Laptop con 6 GB VRAM. Test CUDA e smoke test PPO su CartPole completati. Il test CartPole non è un addestramento della baseline Toki Tori.

Riferimenti Git: `fdbcb45` (configurazione e test preliminari), `0d9411b` (completamento fase 0).

## 4. Fase 1 — Progettazione e sviluppo dell'environment

| Sottofase | Attività | Stato | Risultato atteso |
|---|---|---|---|
| 1.0 | Verifica del setup | Completata | Ambiente operativo per lo sviluppo |
| 1.1 | Meccaniche, alternative e riuso | Chiusura documentale in corso | Regole approvate e documentazione versionata |
| 1.2 | Formalizzazione e progettazione | Da iniziare | Specifica MDP, stato, azioni, transizioni, osservazioni, reward, livelli e architettura |
| 1.3 | Game Engine base | Da iniziare | Griglia, movimento, gravità, scale, uova e reset funzionanti |
| 1.4 | Strumenti, inventario e nemici | Da iniziare | Ponti, pattugliamento, ghiaccio e collisioni simultanee verificati |
| 1.5 | Integrazione Gymnasium | Da iniziare | Interfaccia step/reset e spazi coerenti, controlli di compatibilità |
| 1.6 | Sistema di reward | Da iniziare | Ricompense configurabili e testate, separate dalla logica del gioco |
| 1.7 | Rendering e modalità manuale Pygame | Da iniziare | Demo giocabile con WAIT automatico e logica comune |
| 1.8 | Livelli di training e test | Da iniziare | Tre difficoltà progressive e varianti di test separate e risolvibili |
| 1.9 | Validazione, documentazione e demo | Da iniziare | Test automatici, verifica dei livelli, documentazione e demo per Andrea |

### 4.1 Stato della sottofase 1.1

- [x] Definizione e revisione delle 58 decisioni ENV, comprese quelle superate.
- [x] Valutazione delle alternative implementative; scelta del Game Engine Python personalizzato.
- [x] Recupero del riferimento a VGDL nella chiamata: ispirazione ASCII per lo SLM, non dipendenza obbligatoria.
- [x] `GAME_RULES.md` inserito e versionato nel commit `38757cf`.
- [x] `DECISIONS.md` e `REQUIREMENTS.md` predisposti; inserimento da verificare con Git.
- [ ] Inserimento di `ROADMAP.md`.
- [ ] `DEVELOPMENT_LOG.md` e `OPEN_QUESTIONS.md`.
- [ ] Aggiornamento README e commit/push della documentazione restante.

Ultimo stato Git verificato tramite output del terminale: `38757cf` su `main` e `origin/main`, working tree pulita prima dell'aggiunta degli altri documenti.

### 4.2 Dettaglio della sottofase 1.2

1.2.1 — Introduzione al RL e agli MDP.  
1.2.2 — Formalizzazione dello stato.  
1.2.3 — Spazio delle azioni.  
1.2.4 — Funzione di transizione e casi limite.  
1.2.5 — Stato interno e observation space.  
1.2.6 — Progettazione concettuale del reward.  
1.2.7 — Formato e caricamento dei livelli.  
1.2.8 — Architettura software e responsabilità dei moduli.  
1.2.9 — Redazione di `ENVIRONMENT_DESIGN.md`.

### 4.3 Livelli e criteri di uscita dalla Fase 1

Easy: movimento, uova, scale, piattaforme e ponti, senza nemici. Medium: introduzione dei nemici e del congelamento. Hard: vincoli di risorse e scelte strategiche più articolate. Varianti di test con configurazioni differenti; valutazione anche sui livelli noti. Verifica offline della risolvibilità separata dal Game Engine.

La fase si conclude con regole implementate e testate, reset riproducibile, interfaccia Gymnasium, modalità manuale, mappe risolvibili e documentazione aggiornata. Non comprende l'addestramento degli agenti sperimentali né la selezione dello SLM.

## 5. Fasi successive

### Fase 2 — Revisione con Andrea

Presentare demo, regole, livelli e proposta di reward. Chiarire il congelamento permanente e solido, le penalità per azioni che causano deadlock senza introdurre un solver nel Game Engine e il ruolo dei subgoal durante il testing. Registrare eventuali modifiche prima delle fasi dipendenti.

### Fase 3 — PPO baseline

Studiare PPO, Actor-Critic, policy, value function e iperparametri; usare Stable-Baselines3. Addestrare e verificare la baseline senza pianificazione esterna. Registrare configurazioni, seed, budget, checkpoint, metriche e risultati preliminari. La baseline non coincide con lo smoke test della Fase 0.

### Fase 4 — Planner euristico e integrazione gerarchica

Studiare HRL e subgoal; definire codifica numerica, criteri di raggiungimento e strategia di assegnazione degli obiettivi. Implementare il planner euristico e addestrare il secondo agente. Risolvere prima il dubbio sull'input della policy in inferenza.

### Fase 5 — Analisi preliminare degli SLM

Confrontare indicativamente due modelli preaddestrati, considerando la VRAM disponibile. Usare prompt engineering, senza fine-tuning. Valutare ASCII ispirato a VGDL, descrizione testuale, eventuale JSON/grafo, qualità dei subgoal, formato di output strutturato, latenza e costo. Selezionare un modello e motivare la scelta; non è obbligatorio adottare VGDL.

### Fase 6 — PPO + SLM

Integrare il modello selezionato, parsing dei subgoal e strategia di interrogazione; addestrare il terzo agente. Distinguere il controllo sintattico minimo necessario per l'integrazione dalla validazione strategica della Fase 7. Definire il protocollo di inferenza in coerenza con il chiarimento del tutor.

### Fase 7 — Validazione e replanning

Verificare coerenza e raggiungibilità dei subgoal; gestire output non validi, obiettivi raggiunti o inutili, timeout, cambiamenti dovuti ai nemici e obiettivi irrealizzabili. Implementare correzione/ripianificazione e addestrare il quarto agente. Testare i casi di errore.

### Fase 8 — Valutazione sperimentale

Confrontare le quattro configurazioni con condizioni comuni per quanto possibile, esplicitando eventuali differenze. Separare livelli di training e test; registrare seed e budget, confrontare generalizzazione e apprendimento. Metriche richieste: success rate, average return, mosse medie per completamento, sample efficiency, generalizzazione, numero di interventi SLM, tempo di inferenza e costo computazionale. Definire in anticipo il trattamento dei timeout e dei fallimenti; nessun budget numerico definitivo in questa fase di progettazione.

### Fase 9 — Consegna finale

Preparare report con storia dello sviluppo, motivazioni, teoria, esperimenti, risultati, criticità e limiti. Consolidare il repository e le istruzioni di riproduzione, preparare la presentazione (indicativamente 10 minuti, secondo il tutor) e verificare le modalità di consegna.

## 6. Dipendenze e gestione delle modifiche

Percorso principale: 0 → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9. Documentazione e studio accompagnano tutte le fasi. Le attività future potranno essere riviste in base ai risultati e alle indicazioni del tutor, senza alterare retroattivamente i risultati registrati.

Questioni da risolvere: congelamento permanente e solido (revisione tutor); penalità per deadlock (progettazione reward); subgoal durante inferenza (prima dell'integrazione gerarchica); rappresentazione SLM (Fase 5); budget, seed e protocollo sperimentale (prima degli esperimenti finali).

## 7. Documentazione di riferimento

- `REQUIREMENTS.md`: requisiti del professore, indicazioni del tutor, scelte interne.
- `GAME_RULES.md`: specifica operativa delle meccaniche.
- `DECISIONS.md`: decisioni e revisioni.
- `DEVELOPMENT_LOG.md`: diario cronologico.
- `OPEN_QUESTIONS.md`: questioni aperte e loro risoluzione.
- `ENVIRONMENT_DESIGN.md`: previsto alla conclusione della 1.2.
- `EXPERIMENTS.md`: previsto quando inizierà la registrazione degli esperimenti.
- `README.md`: presentazione, setup e stato sintetico.

Fonti della pianificazione: traccia `ProgettoIA-Toki-Tori.pdf`, chiamata con Andrea del 30/11/2026, pianificazione generale e dettaglio della progettazione dell'ambiente. I criteri di uscita dettagliati sono una proposta organizzativa interna, non ulteriori requisiti imposti dal professore.
