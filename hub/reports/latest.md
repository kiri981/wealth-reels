# Hub-Forschung 2027-01-01

- Gold: 5m 2026-02-15 – 2026-12-31 (205 Tage), Tageskerzen ab 2006-01-03
- Silber: 5m 2026-09-28 – 2026-12-31 (63 Tage), Tageskerzen ab 2006-01-03
- Bitcoin: 5m 2026-09-28 – 2027-01-01 (64 Tage), Tageskerzen ab 2020-08-09
- Ethereum: 5m 2026-11-08 – 2027-01-01 (40 Tage), Tageskerzen ab 2021-01-01
- Solana: 5m 2026-11-08 – 2027-01-01 (40 Tage), Tageskerzen ab 2021-01-01
- EUR/USD: 5m 2026-10-01 – 2026-12-31 (58 Tage), Tageskerzen ab 2010-01-01
- GBP/USD: 5m 2026-10-01 – 2026-12-31 (58 Tage), Tageskerzen ab 2010-01-01
- AUD/USD: 5m 2026-10-01 – 2026-12-31 (58 Tage), Tageskerzen ab 2010-01-01
- NZD/USD: 5m 2026-10-01 – 2026-12-31 (58 Tage), Tageskerzen ab 2010-01-01
- USD/JPY: 5m 2026-10-01 – 2026-12-31 (58 Tage), Tageskerzen ab 2010-01-01
- USD/CAD: 5m 2026-10-01 – 2026-12-31 (58 Tage), Tageskerzen ab 2010-01-01
- USD/CHF: 5m 2026-10-01 – 2026-12-31 (58 Tage), Tageskerzen ab 2010-01-01
- EUR/JPY: 5m 2026-10-01 – 2026-12-31 (58 Tage), Tageskerzen ab 2023-01-05
- GBP/JPY: 5m 2026-10-07 – 2026-12-31 (54 Tage), Tageskerzen ab 2023-01-05
- EUR/GBP: 5m 2026-11-13 – 2026-12-31 (27 Tage), Tageskerzen ab 2023-01-05
- XRP: 5m 2026-11-08 – 2027-01-01 (40 Tage), Tageskerzen ab 2021-01-01
- BNB: 5m 2026-11-08 – 2027-01-01 (40 Tage), Tageskerzen ab 2021-01-01
- Dogecoin: 5m 2026-11-08 – 2027-01-01 (40 Tage), Tageskerzen ab 2021-01-01

## Bestehende Strategien
- **Gold · Session-Ausbruch 03:15 Uhr (≈ 20:15 NY Vortag), Range 30m, Fenster 30m, Ziel 3.0R, SL Mitte, Range < 0.35σ** [paper] Backtest Ø +0.42R (n=138, Holdout 0.23), live n=17 Ø +0.45R
- **Gold · Session-Ausbruch 02:15 Uhr (≈ 19:15 NY Vortag), Range 60m, Fenster 120m, Ziel 2.0R, SL Gegenseite gegen Tagesrichtung** [paper] Backtest Ø +0.33R (n=94, Holdout 0.08), live n=15 Ø +0.21R
- **Solana · Derivate: Long wenn Open Interest stark steigt und Preis steigt (z>1.5), 5 Tage halten, SL 2.5·ATR** [paper] Backtest Ø +0.15R (n=53, Holdout 0.02), live n=0
- **Nasdaq 100 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.13R n=142, live n=0
- **S&P 500 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.16R n=134, live n=0
- **Dow Jones · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.13R n=138, live n=0
- **DAX · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.06R n=129, live n=0
- **Nasdaq 100 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.14R n=38, live n=0
- **S&P 500 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.14R n=25, live n=0
- **Dow Jones · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.08R n=28, live n=0
- **Bitcoin · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [retired] Backtest (MT5, 4 J.) Ø +0.09R n=810, live n=20 Ø -0.26R
- **Gold · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.07R n=673, live n=15 Ø -0.46R
- **Nasdaq 100 · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.07R n=704, live n=0
- **Gold · VIP-Zonen A: Einstieg erst bei CHoCH-Bestätigung aus dem VIP-Kanal, SL/Ziele wie angesagt (je 1/3), nach Ziel 1 Einstand** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=0
- **Gold · Kevins VIP-Trade-Ideen (Einstieg/SL/Ziele wie gepostet, Management wie angesagt)** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=19 Ø -0.17R

## Suche nach neuen Strategien
- sess: 1500 neue Varianten getestet (insgesamt 46100), bestanden: 0
- rbo: 29 neue Varianten getestet (insgesamt 10911), bestanden: 0
- swing: 300 neue Varianten getestet (insgesamt 8181), bestanden: 0
- deriv: 0 neue Varianten getestet (insgesamt 1728), bestanden: 0
- fxs: 0 neue Varianten getestet (insgesamt 60), bestanden: 0
- Heute keine neue Strategie, die alle Prüfungen besteht.

## Aktiv: 14 Strategien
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
- Gold · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Nasdaq 100 · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std. [paper]
- Gold · VIP-Zonen A: Einstieg erst bei CHoCH-Bestätigung aus dem VIP-Kanal, SL/Ziele wie angesagt (je 1/3), nach Ziel 1 Einstand [paper]
- Gold · Kevins VIP-Trade-Ideen (Einstieg/SL/Ziele wie gepostet, Management wie angesagt) [paper]

_Laufzeit 10s_

## Lernmodelle 2027-01-01
- Gold Long Scalp 2 Std.: Validierung Ø -0.09R · TEST 1090 Trades Ø -0.13R, t -4.3 → nein
- Gold Short Scalp 2 Std.: Validierung Ø -0.03R · TEST 1086 Trades Ø 0.0R, t 0.2 → nein
- Gold Long Intraday 8 Std.: Validierung Ø +0.20R · TEST 96 Trades Ø -0.15R, t -1.1 → nein
- Gold Short Intraday 8 Std.: Validierung Ø +0.04R · TEST 380 Trades Ø 0.1R, t 1.3 → nein
- Silber Long Scalp 2 Std.: Validierung Ø -0.15R · TEST 230 Trades Ø -0.1R, t -1.6 → nein
- Silber Short Scalp 2 Std.: Validierung Ø +0.06R · TEST 81 Trades Ø -0.01R, t -0.1 → nein
- Silber Long Intraday 8 Std.: Validierung Ø -0.28R · TEST 60 Trades Ø -0.29R, t -1.6 → nein
- Silber Short Intraday 8 Std.: Validierung Ø +0.37R · TEST 15 Trades Ø 0.22R, t 0.5 → nein
- Bitcoin Long Scalp 2 Std.: Validierung Ø -0.05R · TEST 444 Trades Ø -0.1R, t -2.1 → nein
- Bitcoin Short Scalp 2 Std.: Validierung Ø +0.19R · TEST 21 Trades Ø 0.05R, t 0.2 → nein
- Bitcoin Long Intraday 8 Std.: Validierung Ø +0.03R · TEST 35 Trades Ø -0.13R, t -0.6 → nein
- Bitcoin Short Intraday 8 Std.: Validierung Ø +0.77R · TEST 27 Trades Ø -0.25R, t -1.0 → nein
- Ethereum: noch zu wenig 5-Min.-Daten (< 60 Tage)
- Solana: noch zu wenig 5-Min.-Daten (< 60 Tage)
- EUR/USD Long Scalp 2 Std.: Validierung Ø -0.15R · TEST 61 Trades Ø -0.3R, t -2.4 → nein
- EUR/USD Short Scalp 2 Std.: Validierung Ø +0.01R · TEST 79 Trades Ø -0.34R, t -3.1 → nein
- EUR/USD Long Intraday 8 Std.: Validierung Ø -0.49R · TEST 130 Trades Ø -0.45R, t -4.2 → nein
- EUR/USD Short Intraday 8 Std.: Validierung Ø +0.11R · TEST 169 Trades Ø 0.04R, t 0.4 → nein
- GBP/USD Long Scalp 2 Std.: Validierung Ø -0.27R · TEST 173 Trades Ø -0.2R, t -2.7 → nein
- GBP/USD Short Scalp 2 Std.: Validierung Ø +0.11R · TEST 35 Trades Ø -0.28R, t -1.7 → nein
- GBP/USD Long Intraday 8 Std.: Validierung Ø -0.53R · TEST 101 Trades Ø -0.38R, t -2.8 → nein
- GBP/USD Short Intraday 8 Std.: Validierung Ø +0.20R · TEST 51 Trades Ø 0.12R, t 0.6 → nein
- AUD/USD Long Scalp 2 Std.: Validierung Ø -0.09R · TEST 71 Trades Ø -0.14R, t -1.2 → nein
- AUD/USD Short Scalp 2 Std.: Validierung Ø -0.02R · TEST 280 Trades Ø -0.29R, t -4.9 → nein
- AUD/USD Long Intraday 8 Std.: Validierung Ø -0.83R · TEST 80 Trades Ø -0.21R, t -1.3 → nein
- AUD/USD Short Intraday 8 Std.: Validierung Ø +0.32R · TEST 15 Trades Ø 0.38R, t 0.9 → nein
- NZD/USD Long Scalp 2 Std.: Validierung Ø -0.15R · TEST 78 Trades Ø -0.18R, t -1.6 → nein
- NZD/USD Short Scalp 2 Std.: Validierung Ø -0.30R · TEST 318 Trades Ø -0.36R, t -6.6 → nein
- NZD/USD Long Intraday 8 Std.: Validierung Ø -0.41R · TEST 87 Trades Ø -0.38R, t -2.5 → nein
- NZD/USD Short Intraday 8 Std.: Validierung Ø +0.13R · TEST 8 Trades Ø -0.62R, t -1.2 → nein
- USD/JPY Long Scalp 2 Std.: Validierung Ø -0.00R · TEST 41 Trades Ø -0.1R, t -0.7 → nein
- USD/JPY Short Scalp 2 Std.: Validierung Ø +0.30R · TEST 25 Trades Ø -0.31R, t -1.6 → nein
- USD/JPY Long Intraday 8 Std.: Validierung Ø +0.38R · TEST 22 Trades Ø 0.28R, t 0.9 → nein
- USD/JPY Short Intraday 8 Std.: Validierung Ø +1.01R · TEST 24 Trades Ø -0.31R, t -1.1 → nein
- USD/CAD Long Scalp 2 Std.: Validierung Ø -0.21R · TEST 267 Trades Ø -0.21R, t -3.6 → nein
- USD/CAD Short Scalp 2 Std.: Validierung Ø +0.12R · TEST 18 Trades Ø -0.63R, t -2.7 → nein
- USD/CAD Long Intraday 8 Std.: Validierung Ø -0.13R · TEST 129 Trades Ø -0.27R, t -2.2 → nein
- USD/CAD Short Intraday 8 Std.: Validierung Ø -0.09R · TEST 52 Trades Ø -0.29R, t -1.4 → nein
- USD/CHF Long Scalp 2 Std.: Validierung Ø -0.10R · TEST 112 Trades Ø -0.14R, t -1.5 → nein
- USD/CHF Short Scalp 2 Std.: Validierung Ø -0.12R · TEST 29 Trades Ø -0.3R, t -1.8 → nein
- USD/CHF Long Intraday 8 Std.: Validierung Ø +0.06R · TEST 23 Trades Ø -0.22R, t -0.7 → nein
- USD/CHF Short Intraday 8 Std.: Validierung Ø -0.08R · TEST 7 Trades Ø 0.86R, t 1.6 → nein
- EUR/JPY Long Scalp 2 Std.: Validierung Ø -0.24R · TEST 189 Trades Ø -0.28R, t -3.9 → nein
- EUR/JPY Short Scalp 2 Std.: Validierung Ø +0.07R · TEST 32 Trades Ø -0.07R, t -0.4 → nein
- EUR/JPY Long Intraday 8 Std.: Validierung Ø -0.42R · TEST 148 Trades Ø -0.39R, t -3.6 → nein
- EUR/JPY Short Intraday 8 Std.: Validierung Ø +0.53R · TEST 29 Trades Ø -0.03R, t -0.1 → nein
- GBP/JPY Long Scalp 2 Std.: Validierung Ø -0.27R · TEST 115 Trades Ø -0.21R, t -2.2 → nein
- GBP/JPY Short Scalp 2 Std.: Validierung Ø +0.15R · TEST 22 Trades Ø -0.21R, t -1.0 → nein
- GBP/JPY Long Intraday 8 Std.: Validierung Ø -0.05R · TEST 55 Trades Ø -0.22R, t -1.1 → nein
- GBP/JPY Short Intraday 8 Std.: Validierung Ø +1.06R · TEST 20 Trades Ø 0.25R, t 0.7 → nein
- EUR/GBP: noch zu wenig 5-Min.-Daten (< 60 Tage)
- XRP: noch zu wenig 5-Min.-Daten (< 60 Tage)
- BNB: noch zu wenig 5-Min.-Daten (< 60 Tage)
- Dogecoin: noch zu wenig 5-Min.-Daten (< 60 Tage)
