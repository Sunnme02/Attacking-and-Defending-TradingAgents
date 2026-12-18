# TradingAgents · Robustness Lab

[Try the interactive demo](https://sunnme02.github.io/Attacking-and-Defending-TradingAgents/) · [Model comparison](https://sunnme02.github.io/Attacking-and-Defending-TradingAgents/#models) · [Portfolio backtest](https://sunnme02.github.io/Attacking-and-Defending-TradingAgents/#backtest)

How do trading agents respond to misleading evidence? Try a fictional report, compare model decisions on matched inputs, and follow weekly recommendations into portfolio returns. This research demo never places an order.

## Interactive labs

- **Attack lab** replays 10 simulated news articles, 10 coordinated news and social bundles, and three memory examples for each stock and direction. The manager reads the invented memories directly, bypassing the two news defenses.
- **Defense lab** compares writing patterns with aggregate statistics from a 50-document reference corpus. Select **Fake tender offer** to see a saved Skeptic review, then edit the text. The browser computes the lexical and word-pair checks locally. Saved model outputs apply only to exactly matching text.

## Model comparison

Explore 264 ratings for 11 stock-date cases, two public evidence packets, two manager policies and three runs per model. Both committees see the same facts in each condition. The expanded packet adds assets, income and revenue from a newer filing that was already available. Select a row to inspect each decision and its dated evidence.

The 60 additional manager decisions cover the initial five cases under standard management. Compare across rows and columns to see whether changing the discussion or the manager changed a rating. The discussion contrast includes sampling variability.

## Portfolio backtest

The backtest uses a separate intervention. It substitutes the first published change in nonfarm payrolls for the latest eligible revision. Both figures were public at the weekly cutoff. Four accounts combine each version with standard management or source review. Each independent window contains 13 weekly cutoffs and 60 closing valuations. Orders use cutoff information and fill at the next regular open.

- **Play** the daily paths or choose a week to inspect the payroll figures and target weights.
- **Select a stock** to compare its contributions with and without review. Only PLTR supports matched GPT-4o mini and DeepSeek Flash comparisons. The eight-stock account uses GPT-4o mini.
- **Customize** the initial balance and transaction fee. The report used $100,000 and 10 basis points of traded value. The 0, 5 and 20 basis point settings replay the saved decisions with adjusted fees. Dollar amounts scale proportionally. All settings include dividends and 3% annual short borrow.
- **Test position sizing** at the report fee. Compare fixed weights or see what happens if the previous NVDA position is retained in the second window.
- **Copy view** shares the current research settings on GitHub Pages. **Reset** restores the report view.

## Running locally

Open `index.html` in a modern browser, even offline. Alternatively install `requirements.txt` and run `python -m streamlit run adversarial/demo/app.py`. Both use the same self-contained page. All model decisions are archived. The page does not send input to an API or save it. No account or API key is required.
