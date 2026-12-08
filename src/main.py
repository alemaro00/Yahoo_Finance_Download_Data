from __future__ import annotations

import argparse
import json
import logging
import shutil
import sys
import time
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Callable, Iterable, Sequence, TypeVar

import pandas as pd
import yfinance as yf


LOGGER = logging.getLogger("yahoo-downloader")

# Per scegliere altri simboli, consulta ticker_catalog.py.
DEFAULT_TICKERS = (
    # Globali e mercati emergenti
    "VWCE.MI",  # Vanguard FTSE All-World, Acc (ISIN IE00BK5BQT80)
    "VWRL.MI",  # Vanguard FTSE All-World, Dist (ISIN IE00B3RBWM25)
    "SWDA.MI",  # iShares Core MSCI World (mercati sviluppati), Acc (ISIN IE00B4L5Y983)
    "EIMI.MI",  # iShares Core MSCI Emerging Markets IMI, Acc (ISIN IE00BKM4GZ66)

    # Stati Uniti
    "VUAA.MI",  # Vanguard S&P 500, Acc (ISIN IE00BFMXXD54)
    "VUSA.MI",  # Vanguard S&P 500, Dist (ISIN IE00B3XXRP09)
    "EQQQ.MI",  # Invesco EQQQ Nasdaq-100, Dist (ISIN IE0032077012)

    # Europa e Asia
    "EXSA.MI",  # iShares STOXX Europe 600, Dist (ISIN DE0002635307)
    "IMEU.MI",  # iShares Core MSCI Europe, Dist (ISIN IE00B1YZSC51)
    "CSMIB.MI",  # iShares FTSE MIB, Acc (ISIN IE00B53L4X51)
    "SJPA.MI",  # iShares Core MSCI Japan IMI, Acc (ISIN IE00B4L5YX21)
    "NDIA.MI",  # iShares MSCI India, Acc (ISIN IE00BZCQB185)
)
# DEFAULT_TICKERS = ("SPCX", "ABNB", "AMZN", "AAPL", "MSFT", "NVDA")
DEFAULT_INTERVAL = "60m"
DEFAULT_LOOKBACK_DAYS = 30
INTERACTIVE_LOOKBACK_DAYS = 7
DEFAULT_PREVIEW_ROWS = 10
DEFAULT_FIELDS = ("open", "high", "low", "close", "volume")
SUPPORTED_FIELDS = ("open", "high", "low", "close", "adj_close", "volume")
YAHOO_FIELDS = {
    "open": "Open",
    "high": "High",
    "low": "Low",
    "close": "Close",
    "adj_close": "Adj Close",
    "volume": "Volume",
}
SUPPORTED_INTERVALS = ("1m", "2m", "5m", "15m", "30m", "60m", "90m", "1d", "5d", "1wk", "1mo", "3mo")
INTRADAY_INTERVALS = frozenset({"1m", "2m", "5m", "15m", "30m", "60m", "90m"})

# Yahoo applies these limits to the requested range, not to the amount of data
# returned. Small safety margins avoid failures at the exclusive end boundary.
RETENTION_DAYS: dict[str, int | None] = {
    "1m": 30,
    "2m": 60,
    "5m": 60,
    "15m": 60,
    "30m": 60,
    "60m": 730,
    "90m": 60,
    "1d": None,
    "5d": None,
    "1wk": None,
    "1mo": None,
    "3mo": None,
}
MAX_REQUEST_DAYS: dict[str, int] = {
    "1m": 7,
    "2m": 59,
    "5m": 59,
    "15m": 59,
    "30m": 59,
    "60m": 365,
    "90m": 59,
}
MAX_RETRIES = 3
PromptValue = TypeVar("PromptValue")


class DownloadError(RuntimeError):
    """Raised when Yahoo returns no usable data."""


@dataclass(frozen=True)
class DownloadConfig:
    tickers: tuple[str, ...]
    interval: str
    start: date
    end: date
    fields: tuple[str, ...]
    output_dir: Path
    target_times: tuple[str, ...]
    prepost: bool
    strict: bool
    window_days: int | None = None


def parse_date(value: str) -> date:
    value = value.strip()
    if value.lower() == "oggi":
        return datetime.now(UTC).date()
    try:
        if "/" in value:
            return datetime.strptime(value, "%d/%m/%Y").date()
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Data non valida: {value!r}. Usa GG/MM/AAAA, YYYY-MM-DD o oggi.") from exc


def parse_csv_values(value: str) -> tuple[str, ...]:
    values = tuple(dict.fromkeys(item.strip() for item in value.split(",") if item.strip()))
    if not values:
        raise argparse.ArgumentTypeError("Il valore non può essere vuoto.")
    return values


def parse_tickers(value: str) -> tuple[str, ...]:
    return tuple(dict.fromkeys(item.upper() for item in parse_csv_values(value)))


def parse_fields(value: str) -> tuple[str, ...]:
    fields = tuple(item.lower() for item in parse_csv_values(value))
    invalid = sorted(set(fields) - set(SUPPORTED_FIELDS))
    if invalid:
        raise argparse.ArgumentTypeError(
            f"Campi non validi: {', '.join(invalid)}. Ammessi: {', '.join(SUPPORTED_FIELDS)}."
        )
    return fields


def parse_target_times(value: str) -> tuple[str, ...]:
    result: list[str] = []
    for item in parse_csv_values(value):
        try:
            parsed = datetime.strptime(item, "%H:%M")
        except ValueError as exc:
            raise argparse.ArgumentTypeError(f"Orario non valido: {item!r}. Usa HH:MM in UTC.") from exc
        result.append(parsed.strftime("%H:%M"))
    return tuple(dict.fromkeys(result))


def normalize_interval(value: str) -> str:
    interval = value.strip().lower()
    if interval == "1h":
        interval = "60m"
    if interval not in SUPPORTED_INTERVALS:
        raise argparse.ArgumentTypeError(
            f"Intervallo non valido: {value!r}. Ammessi: {', '.join(SUPPORTED_INTERVALS)}."
        )
    return interval


def oldest_available_date(interval: str, today: date) -> date | None:
    retention = RETENTION_DAYS[interval]
    return today - timedelta(days=retention - 1) if retention is not None else None


def prompt_value(label: str, default: str, parse: Callable[[str], PromptValue]) -> PromptValue:
    while True:
        value = input(f"{label} [{default}]: ").strip()
        try:
            return parse(value or default)
        except argparse.ArgumentTypeError as exc:
            print(exc, file=sys.stderr)


def prompt_download_period(args: argparse.Namespace) -> None:
    today = datetime.now(UTC).date()
    print(f"Timeframe disponibili: {', '.join(SUPPORTED_INTERVALS)} (1h equivale a 60m)")
    args.interval = prompt_value("Quale timeframe vuoi usare?", DEFAULT_INTERVAL, normalize_interval)
    oldest = oldest_available_date(args.interval, today)
    default_start = today - timedelta(days=INTERACTIVE_LOOKBACK_DAYS)
    if oldest is None:
        print(f"Per {args.interval} puoi scegliere un periodo fino a oggi ({today:%d/%m/%Y} UTC).")
    else:
        print(f"Periodo disponibile per {args.interval}: dal {oldest:%d/%m/%Y} a oggi ({today:%d/%m/%Y} UTC).")
        default_start = oldest
    args.start_date = prompt_value("Data iniziale", default_start.strftime("%d/%m/%Y"), parse_date)
    args.end_date = prompt_value("Data finale", today.strftime("%d/%m/%Y"), parse_date)


def build_parser() -> argparse.ArgumentParser:
    today = datetime.now(UTC).date()
    parser = argparse.ArgumentParser(
        description="Scarica dati OHLCV da Yahoo Finance, conserva i timestamp reali e produce file CSV in UTC."
    )
    parser.add_argument("--tickers", type=parse_tickers, default=DEFAULT_TICKERS, help="Ticker separati da virgola.")
    parser.add_argument("--interval", type=normalize_interval, default=DEFAULT_INTERVAL, help="Intervallo Yahoo (1h è alias di 60m).")
    parser.add_argument("--start-date", type=parse_date, default=today - timedelta(days=DEFAULT_LOOKBACK_DAYS),
                        help="Data iniziale inclusa (GG/MM/AAAA, YYYY-MM-DD o oggi).")
    parser.add_argument("--end-date", type=parse_date, default=today,
                        help="Data finale inclusa (GG/MM/AAAA, YYYY-MM-DD o oggi).")
    parser.add_argument("--fields", type=parse_fields, default=DEFAULT_FIELDS, help="Campi separati da virgola.")
    parser.add_argument("--output-dir", type=Path, default=Path("data"))
    parser.add_argument("--show", choices=("pre", "post"), help="Mostra in tabella l'ultimo CSV del tipo scelto.")
    parser.add_argument("--rows", type=int, help=f"Numero di righe da mostrare con --show (default: {DEFAULT_PREVIEW_ROWS}).")
    parser.add_argument(
        "--window-days",
        type=int,
        default=None,
        help="Dimensione massima richiesta; viene comunque limitata automaticamente per l'intervallo.",
    )
    parser.add_argument(
        "--target-times",
        type=parse_target_times,
        default=(),
        help="Filtro opzionale di orari UTC esatti, es. 13:30,14:30. Di default non filtra.",
    )
    parser.add_argument("--prepost", action="store_true", help="Include pre-market/post-market se supportato.")
    parser.add_argument("--strict", action="store_true", help="Termina con errore se anche un ticker non restituisce dati.")
    parser.add_argument("--verbose", action="store_true")
    return parser


def validate_config(args: argparse.Namespace, parser: argparse.ArgumentParser) -> DownloadConfig:
    if args.window_days is not None and args.window_days < 1:
        parser.error("--window-days deve essere almeno 1.")
    if args.start_date > args.end_date:
        parser.error("--start-date deve essere precedente o uguale a --end-date.")

    today = datetime.now(UTC).date()
    oldest = oldest_available_date(args.interval, today)
    if args.start_date > today:
        parser.error(f"Il periodo richiesto è interamente nel futuro (oggi UTC: {today}).")
    if oldest is not None and args.end_date < oldest:
        parser.error(f"Il periodo richiesto precede lo storico {args.interval} disponibile dal {oldest}.")

    start = max(args.start_date, oldest) if oldest is not None else args.start_date
    end = min(args.end_date, today)
    if (start, end) != (args.start_date, args.end_date):
        LOGGER.warning(
            "Periodo %s richiesto dal %s al %s. Scarico la parte disponibile dal %s al %s.",
            args.interval, args.start_date, args.end_date, start, end,
        )

    return DownloadConfig(
        tickers=args.tickers,
        interval=args.interval,
        start=start,
        end=end,
        fields=args.fields,
        output_dir=args.output_dir,
        target_times=args.target_times,
        prepost=args.prepost,
        strict=args.strict,
        window_days=args.window_days,
    )


def iter_windows(
    start: date, end: date, interval: str, requested_window_days: int | None = None
) -> Iterable[tuple[date, date]]:
    max_days = MAX_REQUEST_DAYS.get(interval, (end - start).days + 1)
    if requested_window_days is not None:
        max_days = min(max_days, requested_window_days)
    cursor = start
    while cursor <= end:
        window_end = min(cursor + timedelta(days=max_days - 1), end)
        yield cursor, window_end
        cursor = window_end + timedelta(days=1)


def utc_bounds(window_start: date, window_end: date) -> tuple[datetime, datetime]:
    start = datetime.combine(window_start, datetime.min.time(), tzinfo=UTC)
    requested_end = datetime.combine(window_end + timedelta(days=1), datetime.min.time(), tzinfo=UTC)
    return start, min(requested_end, datetime.now(UTC))


def empty_ohlcv() -> pd.DataFrame:
    return pd.DataFrame(columns=list(YAHOO_FIELDS.values()), index=pd.DatetimeIndex([], name="datetime_utc", tz="UTC"))


def normalize_download_frame(raw: pd.DataFrame | None, ticker: str) -> pd.DataFrame:
    if raw is None or raw.empty:
        return empty_ohlcv()

    frame = raw.copy()
    if isinstance(frame.columns, pd.MultiIndex):
        ticker_level = next(
            (level for level in range(frame.columns.nlevels) if ticker in frame.columns.get_level_values(level)),
            None,
        )
        if ticker_level is None:
            return empty_ohlcv()
        frame = frame.xs(ticker, axis=1, level=ticker_level, drop_level=True)
        if isinstance(frame.columns, pd.MultiIndex) and frame.columns.nlevels == 1:
            frame.columns = frame.columns.get_level_values(0)

    index = pd.DatetimeIndex(frame.index)
    index = index.tz_localize("UTC") if index.tz is None else index.tz_convert("UTC")
    frame.index = index
    frame.index.name = "datetime_utc"
    frame = frame[~frame.index.duplicated(keep="last")].sort_index()
    return frame


def fetch_ticker_window(ticker: str, window_start: date, window_end: date, config: DownloadConfig) -> pd.DataFrame:
    start_dt, end_dt = utc_bounds(window_start, window_end)
    if start_dt >= end_dt:
        return empty_ohlcv()

    last_error: Exception | None = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            raw = yf.download(
                tickers=ticker,
                start=start_dt,
                end=end_dt,
                interval=config.interval,
                auto_adjust=False,
                actions=False,
                prepost=config.prepost,
                group_by="column",
                threads=False,
                progress=False,
                timeout=20,
            )
            frame = normalize_download_frame(raw, ticker)
            if not frame.empty:
                return frame
            last_error = DownloadError("risposta vuota")
        except Exception as exc:
            last_error = exc

        if attempt < MAX_RETRIES:
            delay = 2 ** (attempt - 1)
            LOGGER.warning("%s: tentativo %d/%d fallito (%s); ritento tra %ds", ticker, attempt, MAX_RETRIES, last_error, delay)
            time.sleep(delay)

    LOGGER.error("%s: nessun dato per %s -> %s (%s)", ticker, window_start, window_end, last_error)
    return empty_ohlcv()


def regular_session_pending(ticker: str, now: datetime) -> bool:
    try:
        metadata = yf.Ticker(ticker).get_history_metadata()
        if metadata.get("instrumentType") not in {"EQUITY", "ETF"}:
            return False
        regular = metadata["currentTradingPeriod"]["regular"]
        opens_at = datetime.fromtimestamp(regular["start"], UTC)
    except Exception as exc:
        LOGGER.debug("%s: impossibile verificare l'apertura della seduta (%s)", ticker, exc)
        return False
    return opens_at.date() == now.date() and now < opens_at


def fetch_ticker(ticker: str, config: DownloadConfig) -> pd.DataFrame:
    chunks: list[pd.DataFrame] = []
    windows = list(iter_windows(config.start, config.end, config.interval, config.window_days))
    for number, (window_start, window_end) in enumerate(windows, 1):
        now = datetime.now(UTC)
        if (
            chunks
            and not config.prepost
            and config.interval in INTRADAY_INTERVALS
            and window_start == window_end == now.date()
            and regular_session_pending(ticker, now)
        ):
            LOGGER.debug("%s: finestra di oggi saltata prima dell'apertura della seduta ordinaria", ticker)
            continue
        LOGGER.info("%s: finestra %d/%d (%s -> %s)", ticker, number, len(windows), window_start, window_end)
        chunk = fetch_ticker_window(ticker, window_start, window_end, config)
        if not chunk.empty:
            chunks.append(chunk)

    if not chunks:
        return empty_ohlcv()
    result = pd.concat(chunks).sort_index()
    return result[~result.index.duplicated(keep="last")]


def filter_target_times(frame: pd.DataFrame, target_times: Sequence[str]) -> pd.DataFrame:
    if frame.empty or not target_times:
        return frame
    return frame.loc[frame.index.strftime("%H:%M").isin(target_times)]


def combine_tickers(frames: dict[str, pd.DataFrame], fields: Sequence[str]) -> pd.DataFrame:
    series: list[pd.Series] = []
    for ticker, frame in frames.items():
        for field in fields:
            yahoo_name = YAHOO_FIELDS[field]
            values = frame[yahoo_name] if yahoo_name in frame.columns else pd.Series(index=frame.index, dtype="float64")
            series.append(pd.to_numeric(values, errors="coerce").rename(f"{ticker}_{field}"))

    if not series:
        return pd.DataFrame(index=pd.DatetimeIndex([], name="datetime_utc", tz="UTC"))
    output = pd.concat(series, axis=1, sort=False).sort_index()
    output.index.name = "datetime_utc"
    return output.dropna(how="all")


def build_report(config: DownloadConfig, frames: dict[str, pd.DataFrame], pre: pd.DataFrame, post: pd.DataFrame) -> dict[str, object]:
    coverage: dict[str, object] = {}
    for ticker, frame in frames.items():
        coverage[ticker] = {
            "rows": len(frame),
            "first_utc": frame.index.min().isoformat() if not frame.empty else None,
            "last_utc": frame.index.max().isoformat() if not frame.empty else None,
        }
    missing = [ticker for ticker, frame in frames.items() if frame.empty]
    return {
        "tickers": list(config.tickers),
        "interval": config.interval,
        "requested_start": config.start.isoformat(),
        "requested_end_inclusive": config.end.isoformat(),
        "timezone": "UTC",
        "target_times_utc": list(config.target_times),
        "pre_clean_rows": len(pre),
        "post_clean_rows": len(post),
        "missing_tickers": missing,
        "coverage": coverage,
    }


def output_paths(config: DownloadConfig) -> tuple[Path, Path, Path]:
    tickers_slug = "_".join(ticker.replace("=", "-").replace("^", "") for ticker in config.tickers)
    if len(tickers_slug) > 80:
        tickers_slug = f"{len(config.tickers)}-tickers"
    stem = f"yahoo_{tickers_slug}_{config.interval}_{config.start}_{config.end}"
    return (
        config.output_dir / f"{stem}.pre_clean.csv",
        config.output_dir / f"{stem}.post_clean.csv",
        config.output_dir / f"{stem}.report.json",
    )


def save_results(config: DownloadConfig, frames: dict[str, pd.DataFrame]) -> tuple[Path, Path, Path, dict[str, object]]:
    filtered = {ticker: filter_target_times(frame, config.target_times) for ticker, frame in frames.items()}
    pre = combine_tickers(filtered, config.fields)
    post = pre.dropna(how="any")
    report = build_report(config, filtered, pre, post)
    pre_path, post_path, report_path = output_paths(config)
    config.output_dir.mkdir(parents=True, exist_ok=True)
    pre.to_csv(pre_path, date_format="%Y-%m-%dT%H:%M:%SZ", float_format="%.8f")
    post.to_csv(post_path, date_format="%Y-%m-%dT%H:%M:%SZ", float_format="%.8f")
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return pre_path, post_path, report_path, report


def run(config: DownloadConfig) -> tuple[Path, Path, Path, dict[str, object]]:
    frames = {ticker: fetch_ticker(ticker, config) for ticker in config.tickers}
    missing = [ticker for ticker, frame in frames.items() if frame.empty]
    if len(missing) == len(config.tickers):
        raise DownloadError("Yahoo non ha restituito dati. Controlla connessione, simboli, date e limiti intraday.")
    if config.strict and missing:
        raise DownloadError(f"Ticker senza dati: {', '.join(missing)}")
    return save_results(config, frames)


def show_dataset(path: Path, rows: int = DEFAULT_PREVIEW_ROWS) -> int:
    try:
        frame = pd.read_csv(path, index_col="datetime_utc", nrows=rows)
    except (OSError, ValueError) as exc:
        LOGGER.error("Impossibile leggere il CSV: %s", exc)
        return 1

    print(path.name)
    if frame.empty:
        print("Il CSV contiene solo le intestazioni.")
    else:
        width = shutil.get_terminal_size(fallback=(100, 24)).columns
        print(frame.to_string(line_width=width, na_rep="-"))
    return 0


def show_latest_dataset(output_dir: Path, kind: str, rows: int) -> int:
    pattern = f"*.{kind}_clean.csv"
    try:
        path = max(output_dir.glob(pattern), key=lambda file: (file.stat().st_mtime_ns, file.name), default=None)
    except OSError as exc:
        LOGGER.error("Impossibile trovare il CSV più recente: %s", exc)
        return 1
    if path is None:
        LOGGER.error("Nessun file %s nella cartella %s.", pattern, output_dir)
        return 1
    return show_dataset(path, rows)


def offer_dataset_preview(pre_path: Path, post_path: Path) -> None:
    choices = {"pre": (pre_path,), "post": (post_path,), "entrambe": (pre_path, post_path)}
    try:
        answer = input("Vuoi vedere la tabella? [s/N] ").strip().lower()
        if answer not in {"s", "si", "sì"}:
            return

        choice = input("Quale tabella vuoi vedere? [pre/post/entrambe] ").strip().lower()
        while choice and choice not in choices:
            choice = input("Scegli pre, post o entrambe. Premi Invio per saltare. ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return

    for path in choices.get(choice, ()):
        print()
        show_dataset(path)


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    arguments = sys.argv[1:] if argv is None else argv
    args = parser.parse_args(arguments)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO, format="%(levelname)s: %(message)s")
    if args.rows is not None and (args.show is None or args.rows < 1):
        parser.error("--rows richiede --show e deve essere almeno 1.")
    if args.show:
        return show_latest_dataset(args.output_dir, args.show, args.rows or DEFAULT_PREVIEW_ROWS)

    if not arguments and sys.stdin.isatty():
        try:
            prompt_download_period(args)
        except (EOFError, KeyboardInterrupt):
            print()
            return 130

    config = validate_config(args, parser)

    try:
        pre_path, post_path, _, report = run(config)
    except DownloadError as exc:
        LOGGER.error("%s", exc)
        return 1

    print(
        f"SAVE: Salvati 3 file nella cartella {config.output_dir}, "
        f"file pre clean numero dati: {report['pre_clean_rows']}, "
        f"file post clean numero dati: {report['post_clean_rows']}",
        file=sys.stderr,
    )
    missing = report["missing_tickers"]
    if missing:
        LOGGER.warning("Ticker senza dati: %s", ", ".join(missing))
    if config.target_times and report["pre_clean_rows"] == 0:
        LOGGER.warning(
            "Nessuna barra corrisponde a --target-times. Controlla gli orari UTC disponibili per i ticker scelti."
        )
    if report["pre_clean_rows"] and report["post_clean_rows"] == 0:
        LOGGER.warning(
            "CSV post-clean vuoto: nessun timestamp contiene tutti i ticker e i campi richiesti. "
            "Controlla la copertura nel report e i valori disponibili nel CSV pre-clean."
        )
    if sys.stdin.isatty():
        offer_dataset_preview(pre_path, post_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
