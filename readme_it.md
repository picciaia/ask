# ask

Tool da riga di comando che invia una domanda a un server API compatibile OpenAI (es. vLLM) e stampa la risposta nel terminale, formattata in Markdown grazie alla libreria `rich`.

- `ask.py` — script Python che effettua la richiesta al modello.
- `ask.ps1` — wrapper PowerShell che concatena le argomenti in una singola stringa e li passa a `ask.py`.

## Configurazione predefinita

I valori di default sono definiti direttamente in `ask.py` e possono essere sostituiti tramite i parametri a riga di comando:

| Parametro        | Default                              |
|------------------|--------------------------------------|
| `api_key`        | `YOUR-KEY-HERE`                      |
| `api_base`       | `https://localhost:8000/v1`          |
| `model`          | `Qwen3.8-27B`                  |
| `system_prompt`  | `You are a helpful command line assistant...` |

## Installazione

### 1. Requisiti

- Python 3.8+ installato e raggiungibile come `python` nella riga di comando.
- Moduli Python:

```powershell
pip install openai httpx rich
```

> Nota: `ask.py` importa anche un modulo `animation` (usato per lo spinner "Asking..."): assicurati che sia disponibile nell'ambiente Python usato.

### 2. Aggiungere la cartella alla variabile d'ambiente `Path`

In questo modo `ask` è richiamabile da qualsiasi cartella.

**In modo permanente (da PowerShell, utente):**

```powershell
[Environment]::SetEnvironmentVariable("Path", ([Environment]::GetEnvironmentVariable("Path", "User") + ";D:\repos\ask"), "User")
```

**In modo alternativo (GUI Windows):**

1. Premi `Win + R`, digita `sysdm.cpl` e premi Invio.
2. Scheda **Avanzate** → **Variabili d'ambiente...**
3. In **Variabili utente** seleziona `Path` → **Modifica...**
4. **Nuovo...** → inserisci `D:\repos\ask` (adatta il percorso alla tua installazione) → OK su tutto.

> Apri una **nuova** finestra di terminale perché il `Path` aggiornato sia attivo.

## Utilizzo

### Da PowerShell (wrapper)

Tutta la richiesta va passata come **un unico argomento stringa**, racchiuso tra virgolette:

```powershell
ask "TUTTO IL TESTO DELLA RICHIESTA"
```

Il wrapper `ask.ps1` concatena gli argomenti in una singola stringa e lancia `python ask.py --request "<richiesta>"`.

### Da Python (parametri espliciti)

Per specificare tutti i parametri disponibili:

```powershell
python ask.py --request "La tua domanda" [opzioni]
```

| Parametro            | Descrizione                                              | Esempio |
|----------------------|----------------------------------------------------------|---------|
| `--request`          | **Obbligatorio.** La domanda da inviare al modello      | `--request "Cosa è un vLLM?"` |
| `--api_key`          | API key del servizio OpenAI-compatibile                  | `--api_key "sk-..."` |
| `--api_base`         | Base URL dell'API (endpoint vLLM / OpenAI)               | `--api_base "https://localhost:8000/v1"` |
| `--model`            | Nome del modello da usare                                | `--model "Qwen3.8-27B"` |
| `--system_prompt`    | System prompt da usare                                   | `--system_prompt "Sei un assistente conciso."` |
| `--print_raw_response` | Stampizza la risposta raw (oggetto completo) invece del Markdown formattato | (flag, senza valore) |

Esempio completo:

```powershell
python ask.py `
    --api_base "https://localhost:8000/v1" `
    --model "Qwen3.8-27B" `
    --system_prompt "You are a helpful command line assistant." `
    --request "Spiegami in breve cos'è un vLLM"
```

Senza opzioni, vengono usati i default definiti in `ask.py`.

## Output

- Di default la risposta è resa nel terminale come Markdown formattato (colore e struttura).
- Con `--print_raw_response` viene stampato l'oggetto risposta completo restituito dall'API, utile per debugging.
