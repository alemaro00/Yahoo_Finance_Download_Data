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

Avvia `uv run python src/main.py` in un terminale per scegliere il timeframe e le date. Il programma mostra il periodo disponibile. Premi Invio alle richieste delle date per scaricare dalla prima data disponibile fino a oggi in UTC. Per gli intervalli senza una data minima fissa, la data iniziale predefinita è sette giorni fa.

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

Le date degli esempi sono illustrative. Per impostarle da riga di comando, usa `YYYY-MM-DD`, `GG/MM/AAAA` oppure `oggi`. In modalità non interattiva, senza opzioni, il programma usa gli ultimi 30 giorni, `60m` e i simboli in `DEFAULT_TICKERS`.

## Limiti intraday

Il programma valida le date prima del download e divide automaticamente le richieste in finestre sicure.

| Intervallo | Storico massimo gestito |
|---|---:|
| `1m` | ultimi 30 giorni, richieste da massimo 7 giorni |
| `2m`, `5m`, `15m`, `30m`, `90m` | ultimi 60 giorni |
| `60m` / `1h` | ultimi 730 giorni |
| giornaliero o superiore | nessun limite intraday |

Se il periodo richiesto supera lo storico disponibile, il programma avvisa e scarica le date che rientrano nella finestra. Per esempio, una richiesta di due anni fino a oggi a `5m` scarica gli ultimi 60 giorni. Se il periodo è interamente fuori dalla finestra, il programma segnala un errore.

## Output

Ogni esecuzione produce in `data/` tre file, con ticker, intervallo e date nel nome:

- `*.pre_clean.csv`: unione dei timestamp disponibili; può contenere celle vuote quando i mercati hanno calendari diversi.
- `*.post_clean.csv`: solo timestamp completi per tutti i ticker e campi.
- `*.report.json`: copertura, primo/ultimo timestamp e ticker mancanti.

I timestamp sono quelli reali restituiti da Yahoo. Non viene più applicato lo spostamento artificiale di 30 minuti alle barre `60m`.

In un download misto a `60m`, le barre di azioni ed ETF possono iniziare a `HH:30` e quelle del forex a `HH:00` in UTC. In questo caso il `post_clean.csv` è vuoto anche quando tutti i ticker hanno dati nel `pre_clean.csv`. Prova `uv run python src/main.py --interval 30m` per cercare barre con timestamp comuni.

Filtro opzionale di orari UTC:

```bash
uv run python src/main.py --tickers "CL=F" --interval 5m --target-times "13:30,14:30,15:30"
```

Il filtro usa gli orari UTC esatti. Con `60m`, il minuto di inizio della barra può variare in base al ticker. Controlla gli orari disponibili nel CSV generato senza il filtro.

Dopo il salvataggio, la CLI interattiva ti chiede se vuoi vedere le prime 10 righe del pre-clean, del post-clean o di entrambi.

Puoi anche riaprire in console il CSV più recente del tipo scelto:

```bash
uv run python src/main.py --show post
uv run python src/main.py --show pre --rows 20
```

L'anteprima legge i file già salvati in `data/`. Se hai usato un'altra cartella, passala con `--output-dir`.

## Titoli di Stato

In [src/ticker_catalog.py](src/ticker_catalog.py) trovi i benchmark di rendimento dei Treasury e i futures governativi USA. Puoi usare i ticker Yahoo con `--tickers` o in `DEFAULT_TICKERS`. Per esempio, per scaricare i rendimenti Treasury a 5, 10 e 30 anni:

```bash
uv run python src/main.py --tickers '^FVX,^TNX,^TYX' --interval 1d --fields close
```

## ETF azionari UCITS

La tupla `ETF_AZIONARI_UCITS` in [src/ticker_catalog.py](src/ticker_catalog.py) elenca i ticker Yahoo di Borsa Italiana, con gli ISIN nei commenti. Puoi passare i ticker con `--tickers` o copiare le righe in `DEFAULT_TICKERS`, commenti inclusi. Per cercare una classe nel broker, usa il suo ISIN. La stessa classe può avere più quotazioni, con ticker diversi, come `SWDA.MI` a Milano e `IWDA.AS` ad Amsterdam per l'ISIN `IE00B4L5Y983`. Consulta la [scheda iShares](https://www.ishares.com/uk/individual/en/products/251882/ISHARES_MSCI_WORLD_UCITS_ETF), il [catalogo di Trade Republic Italia](https://assets.traderepublic.com/assets/files/IT/Instrument_Universe_IT_en.pdf) e la [guida di Revolut Italia](https://help.revolut.com/it-IT/help/wealth/stocks/getting-started-with-etf-s/etfs-investment-plans/).

Gli ETF usano gli stessi campi OHLCV delle azioni. I prezzi si riferiscono agli scambi sulla borsa selezionata e il volume misura le quote scambiate. Per confrontare i rendimenti di classi ad accumulazione e distribuzione, puoi richiedere `adj_close`, che tiene conto anche delle distribuzioni. Per analizzare il NAV, il valore netto del patrimonio per quota, consulta lo storico pubblicato dal gestore. Vedi la [guida agli ETF di Investor.gov](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-24).

```bash
uv run python src/main.py --tickers 'VWCE.MI,VWRL.MI' --interval 1d --fields open,high,low,close,adj_close,volume
```

## ETF quotati negli Stati Uniti

`ETF_USA_YAHOO` in [src/ticker_catalog.py](src/ticker_catalog.py) raccoglie i 25 ticker della prima pagina dello screener Yahoo osservata l'8 dicembre 2026, nello stesso ordine e con gli ISIN nei commenti. Nel CSV i prezzi di queste quotazioni sono in USD. [Screener ETF di Yahoo Finance](https://it.finance.yahoo.com/research-hub/screener/etf?start=0&count=25)

```bash
uv run python src/main.py --tickers 'QQQ,VXUS,TLT' --interval 1d
```

## Opzioni

```text
--tickers       lista separata da virgole
--interval      1m, 2m, 5m, 15m, 30m, 60m, 1h, 90m, 1d, 5d, 1wk, 1mo, 3mo
--start-date    data iniziale inclusa, GG/MM/AAAA, YYYY-MM-DD oppure oggi
--end-date      data finale inclusa, GG/MM/AAAA, YYYY-MM-DD oppure oggi
--fields        open,high,low,close,adj_close,volume
--target-times  filtro opzionale HH:MM in UTC
--output-dir    directory di output (default: data)
--show          mostra l'ultimo CSV del tipo scelto (pre o post)
--rows          numero di righe dell'anteprima (default: 10)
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
