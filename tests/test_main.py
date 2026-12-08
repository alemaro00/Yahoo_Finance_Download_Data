from __future__ import annotations

import argparse
import sys
from datetime import UTC, date, datetime
from pathlib import Path

import pandas as pd
import pytest


sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
import main  # noqa: E402


def config(tmp_path: Path, **overrides: object) -> main.DownloadConfig:
    values = {
        "tickers": ("CL=F",),
        "interval": "5m",
        "start": date(2026, 9, 8),
        "end": date(2026, 9, 11),
        "fields": ("close", "volume"),
        "output_dir": tmp_path,
        "target_times": (),
        "prepost": False,
        "strict": True,
        "window_days": None,
    }
    values.update(overrides)
    return main.DownloadConfig(**values)


def yahoo_frame(ticker: str = "CL=F") -> pd.DataFrame:
    index = pd.DatetimeIndex(
        ["2026-09-08T13:00:00Z", "2026-09-08T13:05:00Z", "2026-09-08T13:30:00Z"],
        name="Datetime",
    )
    columns = pd.MultiIndex.from_product(
        [["Adj Close", "Close", "High", "Low", "Open", "Volume"], [ticker]],
        names=["Price", "Ticker"],
    )
    return pd.DataFrame(
        [
            [90.0, 90.0, 91.0, 89.0, 89.5, 100],
            [90.5, 90.5, 91.2, 89.8, 90.0, 110],
            [91.0, 91.0, 91.5, 90.4, 90.5, 120],
        ],
        index=index,
        columns=columns,
    )


def test_parse_tickers_and_interval_alias() -> None:
    assert main.parse_tickers(" cl=f, eurusd=x,CL=F ") == ("CL=F", "EURUSD=X")
    assert main.normalize_interval("1H") == "60m"


def test_intraday_windows_are_capped_automatically() -> None:
    one_minute = list(main.iter_windows(date(2026, 9, 1), date(2026, 9, 11), "1m"))
    five_minute = list(main.iter_windows(date(2026, 7, 14), date(2026, 9, 11), "5m"))

    assert all((end - start).days + 1 <= 7 for start, end in one_minute)
    assert all((end - start).days + 1 <= 59 for start, end in five_minute)
    assert five_minute[-1][1] == date(2026, 9, 11)


def test_normalization_preserves_real_60m_timestamp() -> None:
    raw = yahoo_frame()
    normalized = main.normalize_download_frame(raw, "CL=F")

    assert normalized.index[0] == pd.Timestamp("2026-09-08T13:00:00Z")
    assert normalized.index[0].minute == 0
    assert list(normalized.columns) == ["Adj Close", "Close", "High", "Low", "Open", "Volume"]


def test_target_times_are_an_explicit_exact_filter() -> None:
    normalized = main.normalize_download_frame(yahoo_frame(), "CL=F")
    filtered = main.filter_target_times(normalized, ("13:30",))

    assert list(filtered.index) == [pd.Timestamp("2026-09-08T13:30:00Z")]


def test_run_writes_interval_specific_csv_and_report(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(main.yf, "download", lambda **_: yahoo_frame())

    pre_path, post_path, report_path, report = main.run(config(tmp_path))

    assert "_5m_" in pre_path.name
    assert pre_path.exists() and post_path.exists() and report_path.exists()
    assert report["missing_tickers"] == []
    assert report["pre_clean_rows"] == 3
    output = pd.read_csv(pre_path)
    assert output.columns.tolist() == ["datetime_utc", "CL=F_close", "CL=F_volume"]


def test_partial_download_keeps_valid_tickers(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    def fake_download(**kwargs: object) -> pd.DataFrame:
        ticker = str(kwargs["tickers"])
        return yahoo_frame(ticker) if ticker == "CL=F" else pd.DataFrame()

    monkeypatch.setattr(main.yf, "download", fake_download)
    monkeypatch.setattr(main.time, "sleep", lambda _: None)
    cfg = config(tmp_path, tickers=("CL=F", "BAD"), strict=False)

    pre_path, _, _, report = main.run(cfg)

    assert pre_path.exists()
    assert report["missing_tickers"] == ["BAD"]
    assert report["pre_clean_rows"] == 3


def test_strict_mode_rejects_partial_download(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(
        main,
        "fetch_ticker",
        lambda ticker, _: yahoo_frame(ticker) if ticker == "CL=F" else main.empty_ohlcv(),
    )
    cfg = config(tmp_path, tickers=("CL=F", "BAD"), strict=True)

    with pytest.raises(main.DownloadError, match="BAD"):
        main.run(cfg)


def test_validate_config_rejects_old_5m_range() -> None:
    parser = main.build_parser()
    args = argparse.Namespace(
        tickers=("CL=F",),
        interval="5m",
        start_date=date(2020, 1, 1),
        end_date=date(2020, 1, 2),
        fields=("close",),
        output_dir=Path("data"),
        target_times=(),
        prepost=False,
        strict=False,
        window_days=None,
    )

    with pytest.raises(SystemExit):
        main.validate_config(args, parser)


@pytest.fixture
def fixed_today(monkeypatch: pytest.MonkeyPatch) -> None:
    class FixedDateTime(datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 12, 8, 12, tzinfo=UTC).astimezone(tz)

    monkeypatch.setattr(main, "datetime", FixedDateTime)


@pytest.mark.parametrize(
    ("interval", "start"),
    [("5m", date(2026, 10, 10)), ("60m", date(2024, 12, 9))],
)
def test_interactive_period_shows_available_dates_and_accepts_defaults(
    fixed_today: None, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
    interval: str, start: date,
) -> None:
    answers = iter((interval, "", ""))
    prompts: list[str] = []

    def answer(prompt: str) -> str:
        prompts.append(prompt)
        return next(answers)

    monkeypatch.setattr("builtins.input", answer)
    parser = main.build_parser()
    args = parser.parse_args([])

    main.prompt_download_period(args)
    cfg = main.validate_config(args, parser)

    assert cfg.interval == interval
    assert cfg.start == start
    assert cfg.end == date(2026, 12, 8)
    assert prompts[1:] == [f"Data iniziale [{start:%d/%m/%Y}]: ", "Data finale [08/12/2026]: "]
    assert capsys.readouterr().out.splitlines()[-1] == (
        f"Periodo disponibile per {interval}: dal {start:%d/%m/%Y} a oggi (08/12/2026 UTC)."
    )


def test_period_downloads_available_overlap(fixed_today: None, caplog: pytest.LogCaptureFixture) -> None:
    parser = main.build_parser()
    args = parser.parse_args(["--interval", "5m", "--start-date", "3/10/2026", "--end-date", "10/12/2026"])

    cfg = main.validate_config(args, parser)

    assert (cfg.start, cfg.end) == (date(2026, 10, 10), date(2026, 12, 8))
    assert list(main.iter_windows(cfg.start, cfg.end, cfg.interval)) == [
        (date(2026, 10, 10), date(2026, 12, 7)),
        (date(2026, 12, 8), date(2026, 12, 8)),
    ]
    assert "Scarico la parte disponibile" in caplog.text


@pytest.mark.parametrize(
    ("instrument", "prepost", "opening_hour", "download_count"),
    [
        ("EQUITY", False, 14, 1),
        ("EQUITY", True, 14, 2),
        ("EQUITY", False, 11, 2),
        ("CURRENCY", False, 14, 2),
        (None, False, 14, 2),
    ],
)
def test_today_only_window_uses_confirmed_regular_session(
    fixed_today: None,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    instrument: str | None,
    prepost: bool,
    opening_hour: int,
    download_count: int,
) -> None:
    opening = datetime(2026, 12, 8, opening_hour, 30, tzinfo=UTC).timestamp()
    metadata = {"instrumentType": instrument, "currentTradingPeriod": {"regular": {"start": opening}}}
    monkeypatch.setattr(main.yf.Ticker, "get_history_metadata", lambda _: metadata)
    queried_starts: list[date] = []

    def fake_download(*, start: datetime, **_: object) -> pd.DataFrame:
        day = start.date()
        queried_starts.append(day)
        frame = yahoo_frame("AAPL").iloc[:1]
        return frame.set_axis(pd.DatetimeIndex([pd.Timestamp(day, tz="UTC") + pd.Timedelta(hours=15)]))

    monkeypatch.setattr(main.yf, "download", fake_download)
    cfg = config(
        tmp_path, tickers=("AAPL",), interval="15m", start=date(2026, 12, 7), end=date(2026, 12, 8),
        prepost=prepost, window_days=1,
    )

    assert len(main.fetch_ticker("AAPL", cfg)) == download_count
    assert queried_starts == [date(2026, 12, day) for day in (7, 8)[:download_count]]
