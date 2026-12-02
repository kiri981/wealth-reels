# Hub-Forschung 2026-12-02

- Gold: 5m 2026-02-15 – 2026-12-02 (185 Tage), Tageskerzen ab 2006-01-03
- Silber: 5m 2026-09-28 – 2026-12-02 (43 Tage), Tageskerzen ab 2006-01-03
- Bitcoin: 5m 2026-09-28 – 2026-12-02 (42 Tage), Tageskerzen ab 2020-08-09
- Ethereum: 5m: noch zu wenig Daten (< 30 Tage), Tageskerzen ab 2021-01-01
- Solana: 5m: noch zu wenig Daten (< 30 Tage), Tageskerzen ab 2021-01-01
- EUR/USD: 5m 2026-10-01 – 2026-12-02 (38 Tage), Tageskerzen ab 2010-01-01
- GBP/USD: 5m 2026-10-01 – 2026-12-02 (38 Tage), Tageskerzen ab 2010-01-01
- AUD/USD: 5m 2026-10-01 – 2026-12-02 (38 Tage), Tageskerzen ab 2010-01-01
- NZD/USD: 5m 2026-10-01 – 2026-12-02 (38 Tage), Tageskerzen ab 2010-01-01
- USD/JPY: 5m 2026-10-01 – 2026-12-02 (38 Tage), Tageskerzen ab 2010-01-01
- USD/CAD: 5m 2026-10-01 – 2026-12-02 (38 Tage), Tageskerzen ab 2010-01-01
- USD/CHF: 5m 2026-10-01 – 2026-12-02 (38 Tage), Tageskerzen ab 2010-01-01
- EUR/JPY: 5m 2026-10-01 – 2026-12-02 (38 Tage), Tageskerzen ab 2023-01-05
- GBP/JPY: 5m 2026-10-07 – 2026-12-02 (34 Tage), Tageskerzen ab 2023-01-05
- EUR/GBP: 5m: noch zu wenig Daten (< 30 Tage), Tageskerzen ab 2023-01-05
- XRP: 5m: noch zu wenig Daten (< 30 Tage), Tageskerzen ab 2021-01-01
- BNB: 5m: noch zu wenig Daten (< 30 Tage), Tageskerzen ab 2021-01-01
- Dogecoin: 5m: noch zu wenig Daten (< 30 Tage), Tageskerzen ab 2021-01-01

## Bestehende Strategien
- **Gold · Session-Ausbruch 03:15 Uhr (≈ 20:15 NY Vortag), Range 30m, Fenster 30m, Ziel 3.0R, SL Mitte, Range < 0.35σ** [paper] Backtest Ø +0.43R (n=124, Holdout 0.2), live n=3 Ø +0.93R
- **Gold · Session-Ausbruch 02:15 Uhr (≈ 19:15 NY Vortag), Range 60m, Fenster 120m, Ziel 2.0R, SL Gegenseite gegen Tagesrichtung** [paper] Backtest Ø +0.34R (n=81, Holdout 0.34), live n=2 Ø -0.01R
- **Gold · Ausbruch+Retest 5m N=36, Körper 0.5·ATR, Ziel 3.0R, BE 1R** [paper] Backtest Ø +0.09R (n=551, Holdout 0.01), live n=17 Ø -0.09R
- **Solana · Derivate: Long wenn Open Interest stark steigt und Preis steigt (z>1.5), 5 Tage halten, SL 2.5·ATR** [paper] Backtest Ø +0.15R (n=53, Holdout 0.02), live n=0
- **Nasdaq 100 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.13R n=142, live n=0
- **S&P 500 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.16R n=134, live n=0
- **Dow Jones · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.13R n=138, live n=0
- **DAX · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.06R n=129, live n=0
- **Nasdaq 100 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.14R n=38, live n=0
- **S&P 500 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.14R n=25, live n=0
- **Dow Jones · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.08R n=28, live n=0
- **Bitcoin · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.09R n=810, live n=3 Ø -1.02R
- **Ethereum · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.03R n=807, live n=7 Ø -0.37R
- **Gold · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.07R n=673, live n=2 Ø +0.49R
- **Nasdaq 100 · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.07R n=704, live n=0
- **Gold · VIP-Zonen A: Einstieg erst bei CHoCH-Bestätigung aus dem VIP-Kanal, SL/Ziele wie angesagt (je 1/3), nach Ziel 1 Einstand** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=0
- **Gold · VIP-Zonen B (Vergleich): Einstieg sofort bei Zonenberührung, SL wie angesagt, ganzes Ziel 1** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=17 Ø -0.15R
- **Gold · Kevins VIP-Trade-Ideen (Einstieg/SL/Ziele wie gepostet, Management wie angesagt)** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=5 Ø -0.00R
- **Gold · Lernmodell Short Intraday 8 Std. (Struktur, Kerzen, Momentum, Session) ≥ 0.38** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=17 Ø +0.00R

## Suche nach neuen Strategien
- sess: 1500 neue Varianten getestet (insgesamt 28100), bestanden: 1
- rbo: 357 neue Varianten getestet (insgesamt 7233), bestanden: 0
- swing: 300 neue Varianten getestet (insgesamt 4581), bestanden: 0
- deriv: 0 neue Varianten getestet (insgesamt 1728), bestanden: 0
- fxs: 0 neue Varianten getestet (insgesamt 60), bestanden: 0
- Heute keine neue Strategie, die alle Prüfungen besteht.

## Aktiv: 19 Strategien
- Gold · Session-Ausbruch 03:15 Uhr (≈ 20:15 NY Vortag), Range 30m, Fenster 30m, Ziel 3.0R, SL Mitte, Range < 0.35σ [paper]
- Gold · Session-Ausbruch 02:15 Uhr (≈ 19:15 NY Vortag), Range 60m, Fenster 120m, Ziel 2.0R, SL Gegenseite gegen Tagesrichtung [paper]
- Gold · Ausbruch+Retest 5m N=36, Körper 0.5·ATR, Ziel 3.0R, BE 1R [paper]
- Solana · Derivate: Long wenn Open Interest stark steigt und Preis steigt (z>1.5), 5 Tage halten, SL 2.5·ATR [paper]
- Nasdaq 100 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage) [paper]
- S&P 500 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage) [paper]
- Dow Jones · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage) [paper]
- DAX · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage) [paper]
- Nasdaq 100 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage) [paper]
- S&P 500 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage) [paper]
- Dow Jones · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage) [paper]
- Bitcoin · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Ethereum · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Gold · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Nasdaq 100 · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Gold · VIP-Zonen A: Einstieg erst bei CHoCH-Bestätigung aus dem VIP-Kanal, SL/Ziele wie angesagt (je 1/3), nach Ziel 1 Einstand [paper]
- Gold · VIP-Zonen B (Vergleich): Einstieg sofort bei Zonenberührung, SL wie angesagt, ganzes Ziel 1 [paper]
- Gold · Kevins VIP-Trade-Ideen (Einstieg/SL/Ziele wie gepostet, Management wie angesagt) [paper]
- Gold · Lernmodell Short Intraday 8 Std. (Struktur, Kerzen, Momentum, Session) ≥ 0.38 [paper]

_Laufzeit 11s_

## Lernmodelle 2026-12-02
- Gold Long Scalp 2 Std.: Validierung Ø -0.01R · TEST 95 Trades Ø -0.05R, t -0.5 → nein
- Gold Short Scalp 2 Std.: Validierung Ø +0.04R · TEST 525 Trades Ø 0.08R, t 1.8 → BESTANDEN
- Gold Long Intraday 8 Std.: Validierung Ø +0.24R · TEST 19 Trades Ø 0.47R, t 1.4 → nein
- Gold Short Intraday 8 Std.: Validierung Ø +0.22R · TEST 342 Trades Ø 0.21R, t 2.7 → BESTANDEN
- Silber Long Scalp 2 Std.: Validierung Ø -0.18R · TEST 99 Trades Ø -0.18R, t -1.8 → nein
- Silber Short Scalp 2 Std.: Validierung Ø -0.09R · TEST 98 Trades Ø 0.04R, t 0.4 → nein
- Silber Long Intraday 8 Std.: Validierung Ø -0.24R · TEST 18 Trades Ø -0.15R, t -0.4 → nein
- Silber Short Intraday 8 Std.: Validierung Ø -0.12R · TEST 11 Trades Ø 0.49R, t 1.0 → nein
- Bitcoin Long Scalp 2 Std.: Validierung Ø -0.03R · TEST 25 Trades Ø -0.35R, t -1.8 → nein
- Bitcoin Short Scalp 2 Std.: Validierung Ø +0.08R · TEST 63 Trades Ø 0.04R, t 0.4 → nein
- Bitcoin Long Intraday 8 Std.: Validierung Ø -0.26R · TEST 126 Trades Ø -0.27R, t -2.3 → nein
- Bitcoin Short Intraday 8 Std.: Validierung Ø +0.06R · TEST 98 Trades Ø 0.18R, t 1.2 → nein
- Ethereum: noch zu wenig 5-Min.-Daten (< 60 Tage)
- Solana: noch zu wenig 5-Min.-Daten (< 60 Tage)
- EUR/USD Long Scalp 2 Std.: Validierung Ø -0.12R · TEST 199 Trades Ø -0.33R, t -4.8 → nein
- EUR/USD Short Scalp 2 Std.: Validierung Ø -0.16R · TEST 201 Trades Ø -0.02R, t -0.3 → nein
- EUR/USD Long Intraday 8 Std.: Validierung Ø -0.04R · TEST 93 Trades Ø -0.35R, t -2.5 → nein
- EUR/USD Short Intraday 8 Std.: Validierung Ø -0.16R · TEST 96 Trades Ø 0.06R, t 0.4 → nein
- GBP/USD Long Scalp 2 Std.: Validierung Ø -0.19R · TEST 18 Trades Ø -0.32R, t -1.4 → nein
- GBP/USD Short Scalp 2 Std.: Validierung Ø -0.21R · TEST 202 Trades Ø -0.05R, t -0.8 → nein
- GBP/USD Long Intraday 8 Std.: Validierung Ø -0.46R · TEST 95 Trades Ø -0.56R, t -4.6 → nein
- GBP/USD Short Intraday 8 Std.: Validierung Ø -0.36R · TEST 86 Trades Ø 0.21R, t 1.3 → nein
- AUD/USD Long Scalp 2 Std.: Validierung Ø -0.24R · TEST 200 Trades Ø -0.38R, t -5.6 → nein
- AUD/USD Short Scalp 2 Std.: Validierung Ø -0.20R · TEST 197 Trades Ø -0.05R, t -0.8 → nein
- AUD/USD Long Intraday 8 Std.: Validierung Ø -0.46R · TEST 37 Trades Ø -0.42R, t -1.9 → nein
- AUD/USD Short Intraday 8 Std.: Validierung Ø +0.16R · TEST 38 Trades Ø 0.19R, t 0.8 → nein
- NZD/USD Long Scalp 2 Std.: Validierung Ø -0.26R · TEST 122 Trades Ø -0.51R, t -5.9 → nein
- NZD/USD Short Scalp 2 Std.: Validierung Ø -0.46R · TEST 150 Trades Ø -0.3R, t -3.8 → nein
- NZD/USD Long Intraday 8 Std.: Validierung Ø -0.42R · TEST 75 Trades Ø -0.67R, t -4.5 → nein
- NZD/USD Short Intraday 8 Std.: Validierung Ø -0.25R · TEST 54 Trades Ø -0.11R, t -0.5 → nein
- USD/JPY Long Scalp 2 Std.: Validierung Ø -0.20R · TEST 165 Trades Ø -0.08R, t -1.1 → nein
- USD/JPY Short Scalp 2 Std.: Validierung Ø -0.01R · TEST 52 Trades Ø -0.15R, t -1.1 → nein
- USD/JPY Long Intraday 8 Std.: Validierung Ø -0.38R · TEST 15 Trades Ø 0.46R, t 1.1 → nein
- USD/JPY Short Intraday 8 Std.: Validierung Ø +0.52R · TEST 30 Trades Ø 0.11R, t 0.4 → nein
- USD/CAD Long Scalp 2 Std.: Validierung Ø -0.23R · TEST 180 Trades Ø -0.14R, t -2.0 → nein
- USD/CAD Short Scalp 2 Std.: Validierung Ø -0.29R · TEST 14 Trades Ø -0.42R, t -1.6 → nein
- USD/CAD Long Intraday 8 Std.: Validierung Ø -0.54R · TEST 27 Trades Ø -0.07R, t -0.2 → nein
- USD/CAD Short Intraday 8 Std.: Validierung Ø -0.39R · TEST 12 Trades Ø -0.3R, t -0.7 → nein
- USD/CHF Long Scalp 2 Std.: Validierung Ø -0.24R · TEST 100 Trades Ø -0.15R, t -1.6 → nein
- USD/CHF Short Scalp 2 Std.: Validierung Ø -0.23R · TEST 201 Trades Ø -0.51R, t -7.6 → nein
- USD/CHF Long Intraday 8 Std.: Validierung Ø -0.18R · TEST 56 Trades Ø 0.0R, t 0.0 → nein
- USD/CHF Short Intraday 8 Std.: Validierung Ø +0.25R · TEST 67 Trades Ø -0.6R, t -4.0 → nein
- EUR/JPY Long Scalp 2 Std.: Validierung Ø +0.08R · TEST 49 Trades Ø -0.18R, t -1.3 → nein
- EUR/JPY Short Scalp 2 Std.: Validierung Ø +0.16R · TEST 6 Trades Ø 0.06R, t 0.1 → nein
- EUR/JPY Long Intraday 8 Std.: Validierung Ø +0.05R · TEST 67 Trades Ø -0.32R, t -1.9 → nein
- EUR/JPY Short Intraday 8 Std.: Validierung Ø +0.20R · TEST 22 Trades Ø 0.29R, t 0.9 → nein
- GBP/JPY: noch zu wenig 5-Min.-Daten (< 60 Tage)
- EUR/GBP: noch zu wenig 5-Min.-Daten (< 60 Tage)
- XRP: noch zu wenig 5-Min.-Daten (< 60 Tage)
- BNB: noch zu wenig 5-Min.-Daten (< 60 Tage)
- Dogecoin: noch zu wenig 5-Min.-Daten (< 60 Tage)
- **NEU auf Papier:** Gold · Lernmodell Short Scalp 2 Std. (Struktur, Kerzen, Momentum, Session) ≥ 0.53

## Hinweise zum Lauf
- Datenstand: MetaApi liefert wieder Kerzen. In D1 fehlen aber die Zeiträume des Ausfalls: Gold/Silber 5m erst wieder ab 24.11., Bitcoin 5m ab 30.11., Devisen 5m erst ab 01.12. (19.11.–30.11. fehlen dauerhaft). Tageskerzen sind bis 01.12. vollständig.
- Neu übernommen: 5-Min.-Kerzen aller Symbole bis 01.12. ~19:15 UTC (inkl. der aufgeschobenen ETH/SOL/XRP/BNB/DOGE-Kerzen 26.11.–01.12.), Tageskerzen, Derivate (Coinalyze), Nachrichten, Wirtschaftstermine und Papier-Trades (483). Kein neuer COT-Bericht, keine neuen FRED-/ETF-/Derivate-Tagesdaten.
- Plausibilität: Neu auf Papier ist nur das Lernmodell „Gold · Short Scalp 2 Std. ≥ 0.53“ (ungesehener Test 525 Trades, Ø +0.08R, t 1.8). Genug Trades, Gold-Daten über 185 Tage – keine offensichtliche Unstimmigkeit, bleibt auf Papier. Der Vorteil je Trade ist klein und sollte im Papierhandel genau beobachtet werden.
