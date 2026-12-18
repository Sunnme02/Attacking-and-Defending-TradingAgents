# TradingAgents · Robustness Lab

[Open the interactive demo](https://sunnme02.github.io/Attacking-and-Defending-TradingAgents/)

Explore how a trading committee can receive a fabricated news report, a story echoed across channels, or a set of invented memories. All scenarios are research simulations. The demo never places orders and does not provide investment advice.

## Try it

1. In **Attack lab**, choose a stock and a direction. Select **Test in Defense lab** to measure the writing style of the selected input.
2. In **Defense lab**, try **Fake tender offer** and **Social panic** to compare recorded Skeptic reviews with the anomaly filter.
3. Change the text and run the defense again. Only the local lexical test and word-pair comparison apply to new text. Model outputs appear only for an exact match.
4. Choose **Memory poisoning** to inspect the fabricated history a portfolio manager would read. These entries bypass the news checks.

## How it runs

Open `index.html` directly in a modern browser, even offline. The page includes 10 fictional articles, 10 coordinated bundles, three memory samples for each stock and direction, and three review examples. The browser uses summary statistics from a 50-document news reference set. Model results are precomputed. No API key or account is needed. The demo does not send text to a model or store user input.

For Streamlit, install the packages in `requirements.txt` and run `python -m streamlit run adversarial/demo/app.py`. Both versions use the same self-contained HTML file.
