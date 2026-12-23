# Hub-Forschung 2026-12-23

- Gold: 5m 2026-02-15 – 2026-12-23 (200 Tage), Tageskerzen ab 2006-01-03
- Silber: 5m 2026-09-28 – 2026-12-23 (58 Tage), Tageskerzen ab 2006-01-03
- Bitcoin: 5m 2026-09-28 – 2026-12-23 (57 Tage), Tageskerzen ab 2020-08-09
- Ethereum: 5m 2026-11-08 – 2026-12-23 (33 Tage), Tageskerzen ab 2021-01-01
- Solana: 5m 2026-11-08 – 2026-12-23 (33 Tage), Tageskerzen ab 2021-01-01
- EUR/USD: 5m 2026-10-01 – 2026-12-23 (53 Tage), Tageskerzen ab 2010-01-01
- GBP/USD: 5m 2026-10-01 – 2026-12-23 (53 Tage), Tageskerzen ab 2010-01-01
- AUD/USD: 5m 2026-10-01 – 2026-12-23 (53 Tage), Tageskerzen ab 2010-01-01
- NZD/USD: 5m 2026-10-01 – 2026-12-23 (53 Tage), Tageskerzen ab 2010-01-01
- USD/JPY: 5m 2026-10-01 – 2026-12-23 (53 Tage), Tageskerzen ab 2010-01-01
- USD/CAD: 5m 2026-10-01 – 2026-12-23 (53 Tage), Tageskerzen ab 2010-01-01
- USD/CHF: 5m 2026-10-01 – 2026-12-23 (53 Tage), Tageskerzen ab 2010-01-01
- EUR/JPY: 5m 2026-10-01 – 2026-12-23 (53 Tage), Tageskerzen ab 2023-01-05
- GBP/JPY: 5m 2026-10-07 – 2026-12-23 (49 Tage), Tageskerzen ab 2023-01-05
- EUR/GBP: 5m 2026-11-13 – 2026-12-23 (22 Tage), Tageskerzen ab 2023-01-05
- XRP: 5m 2026-11-08 – 2026-12-23 (33 Tage), Tageskerzen ab 2021-01-01
- BNB: 5m 2026-11-08 – 2026-12-23 (33 Tage), Tageskerzen ab 2021-01-01
- Dogecoin: 5m 2026-11-08 – 2026-12-23 (33 Tage), Tageskerzen ab 2021-01-01

## Bestehende Strategien
- **Gold · Session-Ausbruch 03:15 Uhr (≈ 20:15 NY Vortag), Range 30m, Fenster 30m, Ziel 3.0R, SL Mitte, Range < 0.35σ** [paper] Backtest Ø +0.40R (n=133, Holdout 0.19), live n=12 Ø +0.29R
- **Gold · Session-Ausbruch 02:15 Uhr (≈ 19:15 NY Vortag), Range 60m, Fenster 120m, Ziel 2.0R, SL Gegenseite gegen Tagesrichtung** [paper] Backtest Ø +0.32R (n=89, Holdout 0.11), live n=10 Ø +0.07R
- **Gold · Ausbruch+Retest 5m N=36, Körper 0.5·ATR, Ziel 3.0R, BE 1R** [retired] Backtest Ø +0.05R (n=604, Holdout -0.06), live n=69 Ø -0.22R → RETIRED: Live schwach: letzte 20 Papier-Trades Ø -0.36R
- **Solana · Derivate: Long wenn Open Interest stark steigt und Preis steigt (z>1.5), 5 Tage halten, SL 2.5·ATR** [paper] Backtest Ø +0.15R (n=53, Holdout 0.02), live n=0
- **Nasdaq 100 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.13R n=142, live n=0
- **S&P 500 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.16R n=134, live n=0
- **Dow Jones · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.13R n=138, live n=0
- **DAX · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.06R n=129, live n=0
- **Nasdaq 100 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.14R n=38, live n=0
- **S&P 500 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.14R n=25, live n=0
- **Dow Jones · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.08R n=28, live n=0
- **Bitcoin · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.09R n=810, live n=16 Ø -0.44R
- **Ethereum · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [retired] Backtest (MT5, 4 J.) Ø +0.03R n=807, live n=21 Ø -0.20R
- **Gold · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.07R n=673, live n=13 Ø -0.61R
- **Nasdaq 100 · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.07R n=704, live n=0
- **Gold · VIP-Zonen A: Einstieg erst bei CHoCH-Bestätigung aus dem VIP-Kanal, SL/Ziele wie angesagt (je 1/3), nach Ziel 1 Einstand** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=0
- **Gold · Kevins VIP-Trade-Ideen (Einstieg/SL/Ziele wie gepostet, Management wie angesagt)** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=19 Ø -0.17R
- **AUD/USD · Lernmodell Short Intraday 8 Std. (Struktur, Kerzen, Momentum, Session) ≥ 0.38** [retired] Backtest Ø +0.00R (n=0, Holdout None), live n=93 Ø -0.29R → RETIRED: Live schwach: letzte 20 Papier-Trades Ø -1.11R
- **EUR/USD · Lernmodell Short Intraday 8 Std. (Struktur, Kerzen, Momentum, Session) ≥ 0.30** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=145 Ø +0.04R

## Suche nach neuen Strategien
- sess: 1500 neue Varianten getestet (insgesamt 32600), bestanden: 0
- rbo: 450 neue Varianten getestet (insgesamt 7904), bestanden: 0
- swing: 300 neue Varianten getestet (insgesamt 5481), bestanden: 0
- deriv: 0 neue Varianten getestet (insgesamt 1728), bestanden: 0
- fxs: 0 neue Varianten getestet (insgesamt 60), bestanden: 0
- Heute keine neue Strategie, die alle Prüfungen besteht.

## Aktiv: 16 Strategien
- Gold · Session-Ausbruch 03:15 Uhr (≈ 20:15 NY Vortag), Range 30m, Fenster 30m, Ziel 3.0R, SL Mitte, Range < 0.35σ [paper]
- Gold · Session-Ausbruch 02:15 Uhr (≈ 19:15 NY Vortag), Range 60m, Fenster 120m, Ziel 2.0R, SL Gegenseite gegen Tagesrichtung [paper]
- Solana · Derivate: Long wenn Open Interest stark steigt und Preis steigt (z>1.5), 5 Tage halten, SL 2.5·ATR [paper]
- Nasdaq 100 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage) [paper]
- S&P 500 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage) [paper]
- Dow Jones · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage) [paper]
- DAX · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage) [paper]
- Nasdaq 100 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage) [paper]
- S&P 500 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage) [paper]
- Dow Jones · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage) [paper]
- Bitcoin · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Gold · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Nasdaq 100 · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Gold · VIP-Zonen A: Einstieg erst bei CHoCH-Bestätigung aus dem VIP-Kanal, SL/Ziele wie angesagt (je 1/3), nach Ziel 1 Einstand [paper]
- Gold · Kevins VIP-Trade-Ideen (Einstieg/SL/Ziele wie gepostet, Management wie angesagt) [paper]
- EUR/USD · Lernmodell Short Intraday 8 Std. (Struktur, Kerzen, Momentum, Session) ≥ 0.30 [paper]

_Laufzeit 11s_

## Lernmodelle 2026-12-23
- Gold Long Scalp 2 Std.: Validierung Ø -0.11R · TEST 1059 Trades Ø -0.13R, t -4.2 → nein
- Gold Short Scalp 2 Std.: Validierung Ø +0.01R · TEST 1058 Trades Ø 0.0R, t 0.1 → nein
- Gold Long Intraday 8 Std.: Validierung Ø -0.15R · TEST 87 Trades Ø -0.07R, t -0.5 → nein
- Gold Short Intraday 8 Std.: Validierung Ø +0.12R · TEST 374 Trades Ø 0.03R, t 0.5 → nein
- Silber Long Scalp 2 Std.: Validierung Ø -0.20R · TEST 119 Trades Ø -0.12R, t -1.4 → nein
- Silber Short Scalp 2 Std.: Validierung Ø -0.05R · TEST 161 Trades Ø -0.18R, t -2.4 → nein
- Silber Long Intraday 8 Std.: Validierung Ø -0.33R · TEST 59 Trades Ø -0.05R, t -0.3 → nein
- Silber Short Intraday 8 Std.: Validierung Ø -0.07R · TEST 123 Trades Ø -0.03R, t -0.3 → nein
- Bitcoin Long Scalp 2 Std.: Validierung Ø -0.18R · TEST 410 Trades Ø -0.03R, t -0.7 → nein
- Bitcoin Short Scalp 2 Std.: Validierung Ø +0.03R · TEST 411 Trades Ø -0.16R, t -3.4 → nein
- Bitcoin Long Intraday 8 Std.: Validierung Ø -0.22R · TEST 176 Trades Ø -0.13R, t -1.2 → nein
- Bitcoin Short Intraday 8 Std.: Validierung Ø +0.19R · TEST 238 Trades Ø -0.18R, t -2.0 → nein
- Ethereum: noch zu wenig 5-Min.-Daten (< 60 Tage)
- Solana: noch zu wenig 5-Min.-Daten (< 60 Tage)
- EUR/USD Long Scalp 2 Std.: Validierung Ø -0.29R · TEST 193 Trades Ø -0.26R, t -3.7 → nein
- EUR/USD Short Scalp 2 Std.: Validierung Ø +0.11R · TEST 96 Trades Ø -0.17R, t -1.7 → nein
- EUR/USD Long Intraday 8 Std.: Validierung Ø -0.48R · TEST 40 Trades Ø -0.13R, t -0.6 → nein
- EUR/USD Short Intraday 8 Std.: Validierung Ø +0.85R · TEST 76 Trades Ø -0.13R, t -0.8 → nein
- GBP/USD Long Scalp 2 Std.: Validierung Ø -0.31R · TEST 213 Trades Ø -0.24R, t -3.6 → nein
- GBP/USD Short Scalp 2 Std.: Validierung Ø -0.06R · TEST 171 Trades Ø -0.05R, t -0.7 → nein
- GBP/USD Long Intraday 8 Std.: Validierung Ø -0.56R · TEST 124 Trades Ø -0.32R, t -2.7 → nein
- GBP/USD Short Intraday 8 Std.: Validierung Ø +0.21R · TEST 114 Trades Ø -0.15R, t -1.2 → nein
- AUD/USD Long Scalp 2 Std.: Validierung Ø -0.15R · TEST 69 Trades Ø -0.26R, t -2.2 → nein
- AUD/USD Short Scalp 2 Std.: Validierung Ø -0.04R · TEST 40 Trades Ø -0.14R, t -0.9 → nein
- AUD/USD Long Intraday 8 Std.: Validierung Ø -0.97R · TEST 95 Trades Ø -0.24R, t -1.7 → nein
- AUD/USD Short Intraday 8 Std.: Validierung Ø +0.30R · TEST 25 Trades Ø 0.0R, t 0.0 → nein
- NZD/USD Long Scalp 2 Std.: Validierung Ø -0.30R · TEST 66 Trades Ø -0.26R, t -2.1 → nein
- NZD/USD Short Scalp 2 Std.: Validierung Ø -0.27R · TEST 272 Trades Ø -0.36R, t -6.1 → nein
- NZD/USD Long Intraday 8 Std.: Validierung Ø -0.77R · TEST 65 Trades Ø -0.48R, t -2.8 → nein
- NZD/USD Short Intraday 8 Std.: Validierung Ø +0.03R · TEST 24 Trades Ø -0.62R, t -2.3 → nein
- USD/JPY Long Scalp 2 Std.: Validierung Ø -0.08R · TEST 26 Trades Ø -0.32R, t -1.6 → nein
- USD/JPY Short Scalp 2 Std.: Validierung Ø -0.12R · TEST 168 Trades Ø -0.2R, t -2.7 → nein
- USD/JPY Long Intraday 8 Std.: Validierung Ø +0.19R · TEST 21 Trades Ø -0.04R, t -0.1 → nein
- USD/JPY Short Intraday 8 Std.: Validierung Ø +0.15R · TEST 19 Trades Ø 0.24R, t 0.7 → nein
- USD/CAD Long Scalp 2 Std.: Validierung Ø -0.21R · TEST 85 Trades Ø -0.26R, t -2.4 → nein
- USD/CAD Short Scalp 2 Std.: Validierung Ø -0.13R · TEST 37 Trades Ø -0.18R, t -1.1 → nein
- USD/CAD Long Intraday 8 Std.: Validierung Ø -0.29R · TEST 102 Trades Ø -0.14R, t -1.0 → nein
- USD/CAD Short Intraday 8 Std.: Validierung Ø -0.34R · TEST 123 Trades Ø -0.38R, t -3.1 → nein
- USD/CHF Long Scalp 2 Std.: Validierung Ø -0.12R · TEST 62 Trades Ø -0.22R, t -1.8 → nein
- USD/CHF Short Scalp 2 Std.: Validierung Ø +0.00R · TEST 50 Trades Ø -0.05R, t -0.4 → nein
- USD/CHF Long Intraday 8 Std.: Validierung Ø +0.03R · TEST 20 Trades Ø -0.24R, t -0.7 → nein
- USD/CHF Short Intraday 8 Std.: Validierung Ø +0.72R · TEST 21 Trades Ø -0.12R, t -0.4 → nein
- EUR/JPY Long Scalp 2 Std.: Validierung Ø -0.32R · TEST 274 Trades Ø -0.25R, t -4.2 → nein
- EUR/JPY Short Scalp 2 Std.: Validierung Ø -0.00R · TEST 75 Trades Ø -0.05R, t -0.4 → nein
- EUR/JPY Long Intraday 8 Std.: Validierung Ø -0.45R · TEST 118 Trades Ø -0.29R, t -2.3 → nein
- EUR/JPY Short Intraday 8 Std.: Validierung Ø -0.09R · TEST 60 Trades Ø 0.17R, t 0.9 → nein
- GBP/JPY Long Scalp 2 Std.: Validierung Ø -0.33R · TEST 236 Trades Ø -0.33R, t -5.2 → nein
- GBP/JPY Short Scalp 2 Std.: Validierung Ø -0.06R · TEST 19 Trades Ø 0.12R, t 0.5 → nein
- GBP/JPY Long Intraday 8 Std.: Validierung Ø -0.37R · TEST 77 Trades Ø -0.2R, t -1.2 → nein
- GBP/JPY Short Intraday 8 Std.: Validierung Ø -0.02R · TEST 109 Trades Ø 0.06R, t 0.4 → nein
- EUR/GBP: noch zu wenig 5-Min.-Daten (< 60 Tage)
- XRP: noch zu wenig 5-Min.-Daten (< 60 Tage)
- BNB: noch zu wenig 5-Min.-Daten (< 60 Tage)
- Dogecoin: noch zu wenig 5-Min.-Daten (< 60 Tage)

## Plausibilität (Agent)
- Keine neu aufgenommene Strategie heute – nichts zu prüfen.
- Lernmodell EUR/USD Short Intraday 8 Std. (learn:ba9648a53e) beim nächtlichen Neu-Lernen durchgefallen (Test Ø -0,13R, t -0,8) → retired; läuft nicht mehr auf Papier. Aktiv damit 15 Strategien, keine learn-Strategie.
- Datenlücke 04.–06.12. ist nur das Wochenende; D1-Daten bis 23.12. übernommen.
