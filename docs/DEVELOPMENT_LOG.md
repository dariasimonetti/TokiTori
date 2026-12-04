# Toki Tori AI — Diario di sviluppo

**Versione:** 1.1 — 4 dicembre 2026  
**Progetto:** Applicazione del Hierarchical RL con SLM al gioco Toki Tori  
**Stato:** Fase 0 completata; Fase 1 in corso (chiusura documentale della sottofase 1.1).

## 1. Scopo e convenzioni

Il diario registra cronologicamente attività, motivazioni, problemi, soluzioni e verifiche. Non sostituisce `GAME_RULES.md` (regole operative), `DECISIONS.md` (decisioni), `REQUIREMENTS.md` (requisiti) o `ROADMAP.md` (pianificazione). I risultati sperimentali verranno registrati separatamente quando disponibili.

Ho ricostruito le prime voci a partire dagli appunti di progetto, dalla traccia del professore, dalla trascrizione della chiamata del 30 novembre e dagli output del terminale. Gli intervalli di date evitano di attribuire una data puntuale non verificata a ogni singola decisione. Una scelta approvata non equivale a una funzionalità implementata o testata.

## 2. Cronologia

### 26 novembre 2026 — Analisi iniziale della traccia

- **Attività:** lettura della proposta di progetto e prime domande su PPO, SLM e integrazione gerarchica.
- **Problema:** distinguere il controllo operativo dalla pianificazione strategica e comprendere l'estensione richiesta della simulazione.
- **Esito:** identificati PPO per le azioni primitive, SLM per i subgoal e validazione/replanning come componente separata. Il modello linguistico non decide direttamente le azioni né assegna ricompense dirette.
- **Stato:** analisi preliminare; nessun agente Toki Tori addestrato.

### 30 novembre 2026 — Chiamata con Andrea e organizzazione del progetto

- **Attività:** confronto con il tutor su ambiente, meccaniche, livelli, addestramento, modello linguistico e consegna.
- **Indicazioni:** simulazione semplificata a griglia e grafica essenziale consentite; riuso di risorse consentito; teletrasporto escluso; ponti e congelamento considerati; tre livelli a difficoltà crescente suggeriti. SLM preaddestrato, senza fine-tuning, con sperimentazione dei prompt. VGDL citato soprattutto come ispirazione per una mappa ASCII da fornire allo SLM, non come motore obbligatorio.
- **Problema aperto:** compatibilità tra policy PPO condizionata dal subgoal e indicazione di utilizzare PPO senza SLM in inferenza.
- **Esito:** organizzazione in dieci fasi (0–9), con revisione dell'ambiente da parte del tutor prima dell'addestramento effettivo.
- **Fonti:** trascrizione della chiamata del 30 novembre (in particolare passaggi su meccaniche e VGDL, righe 43 e 95–99); pianificazione generale del progetto.

### 30 novembre – 2 dicembre 2026 — Fase 0: configurazione e organizzazione

- **Attività:** configurazione dell'ambiente Conda, installazione delle dipendenze, verifica hardware/CUDA, inizializzazione di Git e struttura del repository, test preliminari.
- **Configurazione:** Windows; Intel Core i7-12700H; RAM 16 GB; NVIDIA RTX 3060 Laptop GPU, VRAM 6 GB. Python 3.11.18, Conda 26.7.2, Git 2.55.0, pip 26.2.2. Driver NVIDIA 621.24; CUDA supportata dal driver 13.5, Toolkit 12.6, runtime PyTorch 12.8 (valori riportati nelle verifiche iniziali; non sono la stessa misura).
- **Percorsi:** repository `D:\Daria\Desktop\TokiToriAI`; ambiente `D:\conda_envs\toki-tori-ai`. IDE scelto: Visual Studio Code. Repository remoto: `https://github.com/dariasimonetti/TokiTori.git`, branch `main`.
- **Verifiche:** test CUDA e smoke test PPO su CartPole CPU (1024 passi) riportati come superati. Presenti `scripts/check_environment.py` e `scripts/smoke_test_ppo.py`.
- **Esito:** Fase 0 dichiarata completata il 2 dicembre. Il test CartPole verifica l'installazione e l'esecuzione di PPO, non l'apprendimento su Toki Tori.
- **Commit:** `fdbcb45` — Configurazione ambiente e test preliminari PPO; `0d9411b` — completamento fase 0.
- **Limiti:** riproducibilità su un secondo ambiente non ancora verificata; nessun benchmark di training Toki Tori o SLM.

### 2–4 dicembre 2026 — Fase 1.0 e 1.1: verifica e progettazione

**Verifica iniziale (1.0).** Confermati interprete Python dell'ambiente Conda, versione Python e stato Git. La configurazione `.vscode/settings.json` risulta presente nell'albero del repository del 4 dicembre; questo non dimostra da solo quale interprete sia selezionato nell'editor.

**Definizione delle meccaniche (1.1).** Ho scelto una griglia laterale discreta con gravità immediata, gradini automatici, scale, raccolta automatica delle uova, ponti permanenti di una cella, inventari limitati, pattugliamento deterministico e collisioni fatali. Ho definito nove azioni primitive comuni a tutti i livelli, senza orientamento del personaggio, salto libero o teletrasporto.

**Problema: gestione del tempo.** Un sistema che avanza soltanto quando il giocatore umano preme un tasto immobilizzerebbe i nemici durante l'attesa; introdurre attese reali durante il training rallenterebbe invece la raccolta delle esperienze. Soluzione: un unico engine a passi logici, WAIT automatico a tick nella modalità manuale, azioni esplicite PPO senza attese reali durante il training. Approvati movimenti simultanei con precedenza logica degli strumenti e controllo conservativo delle collisioni lungo cadute e gradini (ENV-037–040, ENV-054).

**Problema: meccanica di congelamento.** Inizialmente avevo considerato un congelamento temporaneo e attraversabile, con portata configurabile. Ho deciso prima di eliminare il limite di distanza, poi di trasformare definitivamente il nemico in un blocco solido permanente. Motivazioni: riuso della logica dei gradini, eliminazione dei timer di scongelamento e possibilità di creare o bloccare percorsi. La scelta è approvata internamente, non ancora dal tutor; non è una dimostrazione di migliori prestazioni degli agenti. Il raggio colpisce il primo nemico nella direzione scelta, fermandosi agli ostacoli solidi o ai confini; un nemico già congelato lo interrompe senza consumo. Riferimenti: ENV-028–033, ENV-041–042, ENV-051–052.

**Problema: riuso o sviluppo personalizzato.** Valutazione progettuale di Two Tribes Engine, PyVGDL e MiniGrid come possibili riferimenti. Ho scelto un engine Python personalizzato, separato da Gymnasium e Pygame (ENV-053), per controllare direttamente gravità, strumenti e transizioni. Nessun framework alternativo installato o sottoposto a benchmark; la valutazione non costituisce un audit completo delle licenze o della compatibilità.

**Revisione dei casi limite.** Approvate regole su collisioni durante traiettorie multiple, ostacoli nel pattugliamento, conflitti tra nemici, accesso alle scale e uova intrappolate nel ghiaccio (ENV-054–058). Rimangono da formalizzare dettagli algoritmici delle transizioni nella 1.2; non sono ancora stati eseguiti test del Game Engine.

### 4 dicembre 2026 — Consolidamento della documentazione

- Completata la discussione di 58 identificativi ENV, includendo revisioni e regole storiche superate.
- Recuperato il passaggio originale su VGDL nella chiamata: ASCII è una rappresentazione candidata per l'input dello SLM, da confrontare con alternative nelle fasi successive.
- Verificato il passaggio sul congelamento temporaneo: proposto dal tutor come possibilità; la variante che ho scelto permanente e solida sarà presentata in Fase 2.
- Redatto `GAME_RULES.md` v1.0 e inserito in `docs/`. Ho effettuato il commit `38757cf` — individuazione delle regole di gioco.
- Output Git verificato: `HEAD -> main, origin/main` sul commit `38757cf`; working tree clean e branch allineato al riferimento remoto locale. Nessuna riscrittura della cronologia necessaria.
- Ho predisposto `DECISIONS.md`, `REQUIREMENTS.md` e `ROADMAP.md`. Recuperata anche la traccia originale del professore per il registro dei requisiti. L'inserimento dei documenti successivi al commit non è ancora stato verificato via Git.
- Individuato un requisito da approfondire: la traccia richiede penalità per azioni che rendono irrisolvibile il livello, mentre ENV-047 esclude il rilevamento automatico nel Game Engine. La soluzione va definita nel reward o concordata con Andrea; il timeout da solo non dimostra il soddisfacimento del requisito.
- Ho predisposto il diario, il registro `OPEN_QUESTIONS.md` e l'aggiornamento del README. Restano la verifica dei documenti e il commit/push della documentazione.

## 3. Evidenze e stato delle verifiche

| Verifica | Stato al 4 dicembre 2026 |
|---|---|
| Configurazione Python/Conda e CUDA | Superata secondo gli output e il riepilogo della Fase 0 |
| PPO CartPole CPU | Smoke test superato, 1024 passi |
| Versionamento delle regole | Commit `38757cf` presente, allineato a `origin/main` secondo Git locale |
| Regole ENV-001–058 | Discussione e approvazione interna concluse; alcune revisionate o superate |
| Game Engine Toki Tori | Non implementato |
| Test unitari e integrazione Gymnasium Toki Tori | Non eseguiti |
| Risolvibilità dei livelli | Non verificata; livelli da progettare |
| Training e confronto degli agenti Toki Tori | Non iniziati |
| Selezione e benchmark SLM | Non iniziati |
| Approvazione dell'ambiente da parte del tutor | Prevista in Fase 2 |

## 4. Prossime attività

1. Completare la documentazione della 1.1 e verificarne il versionamento.
2. Formalizzare MDP, stato, azioni, transizioni, osservazioni, reward concettuale, formato livelli e responsabilità dei moduli (1.2).
3. Implementare e testare progressivamente l'engine, senza anticipare l'integrazione SLM o il training sperimentale.
4. Presentare l'ambiente e le scelte ancora da confermare ad Andrea in Fase 2.

## 5. Modello per le prossime voci

### AAAA-MM-GG — Fase X.Y: titolo

- **Obiettivo:**
- **Attività svolte:**
- **Problemi incontrati:**
- **Alternative e soluzione adottata:**
- **Verifiche eseguite ed esiti:**
- **Decisioni e file interessati:**
- **Commit (se disponibile):**
- **Limitazioni e questioni aperte:**
- **Prossima attività:**

Compilare soltanto con informazioni effettivamente disponibili; non anticipare risultati di test o assegnare hash non verificati.
