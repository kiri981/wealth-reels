# Hub-Forschung 2026-12-31

> ⚠️ Hinweis: Neue Daten aus D1 konnten heute nicht übernommen werden (Cloudflare-Verbindung muss neu verbunden werden). Bewertung auf Datenstand 30.12.2026.

- Gold: 5m 2026-02-15 – 2026-12-30 (204 Tage), Tageskerzen ab 2006-01-03
- Silber: 5m 2026-09-28 – 2026-12-30 (62 Tage), Tageskerzen ab 2006-01-03
- Bitcoin: 5m 2026-09-28 – 2026-12-30 (62 Tage), Tageskerzen ab 2020-08-09
- Ethereum: 5m 2026-11-08 – 2026-12-30 (38 Tage), Tageskerzen ab 2021-01-01
- Solana: 5m 2026-11-08 – 2026-12-30 (38 Tage), Tageskerzen ab 2021-01-01
- EUR/USD: 5m 2026-10-01 – 2026-12-30 (57 Tage), Tageskerzen ab 2010-01-01
- GBP/USD: 5m 2026-10-01 – 2026-12-30 (57 Tage), Tageskerzen ab 2010-01-01
- AUD/USD: 5m 2026-10-01 – 2026-12-30 (57 Tage), Tageskerzen ab 2010-01-01
- NZD/USD: 5m 2026-10-01 – 2026-12-30 (57 Tage), Tageskerzen ab 2010-01-01
- USD/JPY: 5m 2026-10-01 – 2026-12-30 (57 Tage), Tageskerzen ab 2010-01-01
- USD/CAD: 5m 2026-10-01 – 2026-12-30 (57 Tage), Tageskerzen ab 2010-01-01
- USD/CHF: 5m 2026-10-01 – 2026-12-30 (57 Tage), Tageskerzen ab 2010-01-01
- EUR/JPY: 5m 2026-10-01 – 2026-12-30 (57 Tage), Tageskerzen ab 2023-01-05
- GBP/JPY: 5m 2026-10-07 – 2026-12-30 (53 Tage), Tageskerzen ab 2023-01-05
- EUR/GBP: 5m 2026-11-13 – 2026-12-30 (26 Tage), Tageskerzen ab 2023-01-05
- XRP: 5m 2026-11-08 – 2026-12-30 (38 Tage), Tageskerzen ab 2021-01-01
- BNB: 5m 2026-11-08 – 2026-12-30 (38 Tage), Tageskerzen ab 2021-01-01
- Dogecoin: 5m 2026-11-08 – 2026-12-30 (38 Tage), Tageskerzen ab 2021-01-01

## Bestehende Strategien
- **Gold · Session-Ausbruch 03:15 Uhr (≈ 20:15 NY Vortag), Range 30m, Fenster 30m, Ziel 3.0R, SL Mitte, Range < 0.35σ** [paper] Backtest Ø +0.40R (n=136, Holdout 0.16), live n=15 Ø +0.29R
- **Gold · Session-Ausbruch 02:15 Uhr (≈ 19:15 NY Vortag), Range 60m, Fenster 120m, Ziel 2.0R, SL Gegenseite gegen Tagesrichtung** [paper] Backtest Ø +0.31R (n=92, Holdout -0.01), live n=13 Ø +0.05R
- **Solana · Derivate: Long wenn Open Interest stark steigt und Preis steigt (z>1.5), 5 Tage halten, SL 2.5·ATR** [paper] Backtest Ø +0.15R (n=53, Holdout 0.02), live n=0
- **Nasdaq 100 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.13R n=142, live n=0
- **S&P 500 · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.16R n=134, live n=0
- **Dow Jones · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.13R n=138, live n=0
- **DAX · IBS: Kauf, wenn Schluss im unteren 20 % der Tagesspanne; raus bei Schluss > Vortageshoch (max. 5 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.06R n=129, live n=0
- **Nasdaq 100 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.14R n=38, live n=0
- **S&P 500 · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.14R n=25, live n=0
- **Dow Jones · Turnaround Tuesday: Montag ≥ 0,5 % im Minus → Kauf; raus bei Schluss > Vortageshoch (max. 4 Tage)** [paper] Backtest (MT5, 4 J.) Ø +0.08R n=28, live n=0
- **Bitcoin · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.09R n=810, live n=18 Ø -0.34R
- **Gold · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.07R n=673, live n=14 Ø -0.64R
- **Nasdaq 100 · TBO Trend-Breakout 1 Std.: 30-Kerzen-Ausbruch mit EMA 200, SL 2·ATR, Ziel 2R, max. 48 Std.** [paper] Backtest (MT5, 4 J.) Ø +0.07R n=704, live n=0
- **Gold · VIP-Zonen A: Einstieg erst bei CHoCH-Bestätigung aus dem VIP-Kanal, SL/Ziele wie angesagt (je 1/3), nach Ziel 1 Einstand** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=0
- **Gold · Kevins VIP-Trade-Ideen (Einstieg/SL/Ziele wie gepostet, Management wie angesagt)** [paper] Backtest Ø +0.00R (n=0, Holdout None), live n=19 Ø -0.17R

## Suche nach neuen Strategien
- sess: 1500 neue Varianten getestet (insgesamt 44600), bestanden: 0
- rbo: 81 neue Varianten getestet (insgesamt 10882), bestanden: 0
- swing: 300 neue Varianten getestet (insgesamt 7881), bestanden: 0
- deriv: 0 neue Varianten getestet (insgesamt 1728), bestanden: 0
- fxs: 0 neue Varianten getestet (insgesamt 60), bestanden: 0
- Heute keine neue Strategie, die alle Prüfungen besteht.

## Aktiv: 15 Strategien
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

_Laufzeit 13s_

## Lernmodelle 2026-12-31
- Gold Long Scalp 2 Std.: Validierung Ø -0.08R · TEST 1080 Trades Ø -0.14R, t -4.6 → nein
- Gold Short Scalp 2 Std.: Validierung Ø -0.04R · TEST 1077 Trades Ø 0.01R, t 0.5 → nein
- Gold Long Intraday 8 Std.: Validierung Ø +0.18R · TEST 89 Trades Ø -0.15R, t -1.0 → nein
- Gold Short Intraday 8 Std.: Validierung Ø +0.03R · TEST 381 Trades Ø 0.1R, t 1.4 → nein
- Silber Long Scalp 2 Std.: Validierung Ø -0.16R · TEST 173 Trades Ø -0.13R, t -1.7 → nein
- Silber Short Scalp 2 Std.: Validierung Ø +0.08R · TEST 78 Trades Ø -0.06R, t -0.5 → nein
- Silber Long Intraday 8 Std.: Validierung Ø -0.15R · TEST 58 Trades Ø -0.15R, t -0.8 → nein
- Silber Short Intraday 8 Std.: Validierung Ø +0.29R · TEST 21 Trades Ø 0.11R, t 0.3 → nein
- Bitcoin Long Scalp 2 Std.: Validierung Ø +0.00R · TEST 60 Trades Ø -0.1R, t -0.8 → nein
- Bitcoin Short Scalp 2 Std.: Validierung Ø +0.24R · TEST 23 Trades Ø -0.16R, t -0.8 → nein
- Bitcoin Long Intraday 8 Std.: Validierung Ø +0.07R · TEST 34 Trades Ø -0.1R, t -0.4 → nein
- Bitcoin Short Intraday 8 Std.: Validierung Ø +1.08R · TEST 17 Trades Ø -0.49R, t -1.7 → nein
- Ethereum: noch zu wenig 5-Min.-Daten (< 60 Tage)
- Solana: noch zu wenig 5-Min.-Daten (< 60 Tage)
- EUR/USD Long Scalp 2 Std.: Validierung Ø -0.19R · TEST 221 Trades Ø -0.34R, t -5.3 → nein
- EUR/USD Short Scalp 2 Std.: Validierung Ø +0.16R · TEST 61 Trades Ø -0.28R, t -2.2 → nein
- EUR/USD Long Intraday 8 Std.: Validierung Ø -0.37R · TEST 130 Trades Ø -0.47R, t -4.4 → nein
- EUR/USD Short Intraday 8 Std.: Validierung Ø +0.11R · TEST 31 Trades Ø -0.65R, t -3.2 → nein
- GBP/USD Long Scalp 2 Std.: Validierung Ø -0.26R · TEST 212 Trades Ø -0.24R, t -3.6 → nein
- GBP/USD Short Scalp 2 Std.: Validierung Ø -0.07R · TEST 87 Trades Ø -0.13R, t -1.3 → nein
- GBP/USD Long Intraday 8 Std.: Validierung Ø -0.32R · TEST 35 Trades Ø -0.57R, t -2.8 → nein
- GBP/USD Short Intraday 8 Std.: Validierung Ø +0.11R · TEST 31 Trades Ø -0.31R, t -1.2 → nein
- AUD/USD Long Scalp 2 Std.: Validierung Ø -0.18R · TEST 122 Trades Ø -0.18R, t -2.1 → nein
- AUD/USD Short Scalp 2 Std.: Validierung Ø -0.11R · TEST 284 Trades Ø -0.22R, t -3.8 → nein
- AUD/USD Long Intraday 8 Std.: Validierung Ø -0.96R · TEST 110 Trades Ø -0.26R, t -1.9 → nein
- AUD/USD Short Intraday 8 Std.: Validierung Ø +0.16R · TEST 30 Trades Ø -0.01R, t -0.0 → nein
- NZD/USD Long Scalp 2 Std.: Validierung Ø -0.14R · TEST 46 Trades Ø -0.22R, t -1.5 → nein
- NZD/USD Short Scalp 2 Std.: Validierung Ø -0.38R · TEST 306 Trades Ø -0.35R, t -6.4 → nein
- NZD/USD Long Intraday 8 Std.: Validierung Ø -0.30R · TEST 65 Trades Ø -0.5R, t -3.0 → nein
- NZD/USD Short Intraday 8 Std.: Validierung Ø +0.02R · TEST 9 Trades Ø -1.05R, t -3.0 → nein
- USD/JPY Long Scalp 2 Std.: Validierung Ø -0.05R · TEST 65 Trades Ø -0.14R, t -1.2 → nein
- USD/JPY Short Scalp 2 Std.: Validierung Ø -0.00R · TEST 28 Trades Ø -0.23R, t -1.3 → nein
- USD/JPY Long Intraday 8 Std.: Validierung Ø +0.20R · TEST 24 Trades Ø 0.16R, t 0.5 → nein
- USD/JPY Short Intraday 8 Std.: Validierung Ø +0.38R · TEST 29 Trades Ø 0.06R, t 0.2 → nein
- USD/CAD Long Scalp 2 Std.: Validierung Ø -0.23R · TEST 241 Trades Ø -0.24R, t -3.9 → nein
- USD/CAD Short Scalp 2 Std.: Validierung Ø -0.05R · TEST 37 Trades Ø -0.17R, t -1.1 → nein
- USD/CAD Long Intraday 8 Std.: Validierung Ø -0.25R · TEST 133 Trades Ø -0.09R, t -0.7 → nein
- USD/CAD Short Intraday 8 Std.: Validierung Ø +0.05R · TEST 38 Trades Ø -0.46R, t -2.1 → nein
- USD/CHF Long Scalp 2 Std.: Validierung Ø -0.11R · TEST 169 Trades Ø -0.14R, t -1.8 → nein
- USD/CHF Short Scalp 2 Std.: Validierung Ø +0.08R · TEST 55 Trades Ø -0.2R, t -1.7 → nein
- USD/CHF Long Intraday 8 Std.: Validierung Ø +0.29R · TEST 19 Trades Ø -0.46R, t -1.5 → nein
- USD/CHF Short Intraday 8 Std.: Validierung Ø +0.26R · TEST 23 Trades Ø 0.3R, t 1.0 → nein
- EUR/JPY Long Scalp 2 Std.: Validierung Ø -0.22R · TEST 296 Trades Ø -0.26R, t -4.6 → nein
- EUR/JPY Short Scalp 2 Std.: Validierung Ø -0.23R · TEST 311 Trades Ø -0.2R, t -3.7 → nein
- EUR/JPY Long Intraday 8 Std.: Validierung Ø -0.25R · TEST 127 Trades Ø -0.2R, t -1.6 → nein
- EUR/JPY Short Intraday 8 Std.: Validierung Ø +0.04R · TEST 35 Trades Ø 0.12R, t 0.5 → nein
- GBP/JPY Long Scalp 2 Std.: Validierung Ø -0.25R · TEST 251 Trades Ø -0.31R, t -5.0 → nein
- GBP/JPY Short Scalp 2 Std.: Validierung Ø +0.15R · TEST 29 Trades Ø -0.02R, t -0.1 → nein
- GBP/JPY Long Intraday 8 Std.: Validierung Ø -0.16R · TEST 43 Trades Ø -0.21R, t -0.9 → nein
- GBP/JPY Short Intraday 8 Std.: Validierung Ø +1.04R · TEST 22 Trades Ø 0.4R, t 1.2 → nein
- EUR/GBP: noch zu wenig 5-Min.-Daten (< 60 Tage)
- XRP: noch zu wenig 5-Min.-Daten (< 60 Tage)
- BNB: noch zu wenig 5-Min.-Daten (< 60 Tage)
- Dogecoin: noch zu wenig 5-Min.-Daten (< 60 Tage)
