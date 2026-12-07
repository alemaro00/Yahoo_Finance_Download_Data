# Yahoo Finance Download Data

CLI per dati storici OHLCV di azioni, ETF, forex, crypto e futures Yahoo Finance. I timestamp sono convertiti in UTC senza spostamenti artificiali e i ticker si impostano da riga di comando.

> Yahoo Finance è una fonte non ufficiale, adatta soprattutto a uso personale e di ricerca. I limiti intraday sono imposti dal provider e non possono essere aggirati dividendo una richiesta in più finestre.

## Installazione

Richiede Python 3.11 o successivo.

```bash
uv sync
# oppure: python -m pip install -r requirements.txt
```

## Esempi

Scaricare `CL=F` a 5 minuti:

```bash
uv run python src/main.py \
  --tickers "CL=F" \
  --interval 5m \
  --start-date 2026-09-08 \
  --end-date 2026-09-11
```

Scaricare futures, forex e un ETF a 60 minuti:

```bash
uv run python src/main.py \
  --tickers "CL=F,GC=F,EURUSD=X,SPY" \
  --interval 60m \
  --start-date 2026-01-01 \
  --end-date 2026-09-11
```

Le date sono illustrative: `--end-date` non può superare la data UTC corrente. Senza argomenti, il programma usa gli ultimi 30 giorni, `60m` e i ticker `SPY, QQQ, GLD, AAPL, MSFT, NVDA, EURUSD=X, GBPUSD=X, GC=F, CL=F`.

## Limiti intraday

Il programma valida le date prima del download e divide automaticamente le richieste in finestre sicure.

| Intervallo | Storico massimo gestito |
|---|---:|
| `1m` | ultimi 30 giorni, richieste da massimo 7 giorni |
| `2m`, `5m`, `15m`, `30m`, `90m` | ultimi 60 giorni |
| `60m` / `1h` | ultimi 730 giorni |
| giornaliero o superiore | nessun limite intraday |

Se si richiede `5m` per due anni, il programma termina con un messaggio esplicito. Yahoo non conserva quello storico a 5 minuti: serve un provider storico dedicato.

## Output

Ogni esecuzione produce in `data/` tre file, con ticker, intervallo e date nel nome:

- `*.pre_clean.csv`: unione dei timestamp disponibili; può contenere celle vuote quando i mercati hanno calendari diversi.
- `*.post_clean.csv`: solo timestamp completi per tutti i ticker e campi.
- `*.report.json`: copertura, primo/ultimo timestamp e ticker mancanti.

I timestamp sono quelli reali restituiti da Yahoo. Non viene più applicato lo spostamento artificiale di 30 minuti alle barre `60m`.

Con i ticker predefiniti a `60m`, le barre di azioni ed ETF possono iniziare a `HH:30` e quelle del forex a `HH:00` in UTC. In questo caso il `post_clean.csv` è vuoto anche quando tutti i ticker hanno dati nel `pre_clean.csv`. Prova `uv run python src/main.py --interval 30m` per cercare barre con timestamp comuni.

Filtro opzionale di orari UTC:

```bash
uv run python src/main.py --tickers "CL=F" --interval 5m --target-times "13:30,14:30,15:30"
```

Il filtro usa gli orari UTC esatti. Con `60m`, il minuto di inizio della barra può variare in base al ticker. Controlla gli orari disponibili nel CSV generato senza il filtro.

## Opzioni

```text
--tickers       lista separata da virgole
--interval      1m, 2m, 5m, 15m, 30m, 60m, 1h, 90m, 1d, 5d, 1wk, 1mo, 3mo
--start-date    data iniziale inclusa, YYYY-MM-DD
--end-date      data finale inclusa, YYYY-MM-DD
--fields        open,high,low,close,adj_close,volume
--target-times  filtro opzionale HH:MM in UTC
--output-dir    directory di output (default: data)
--window-days   limite opzionale; il programma applica comunque il massimo sicuro
--prepost       include sessioni estese quando disponibili
--strict        fallisce se un ticker non restituisce dati
--verbose       log dettagliato
```

Il download avviene ticker per ticker: il fallimento di un simbolo non elimina i dati validi degli altri. Usa `--strict` nei processi automatici se vuoi trattare una copertura parziale come errore.

## Test

```bash
uv run pytest
```

I test unitari non richiedono rete.
