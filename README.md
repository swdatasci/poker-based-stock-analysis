# After the Close

[**Read the trade journal →**](https://poker.caeluminvest.com/)

Poker-based stock analysis from SwDataSci. We review the evidence behind an entry, the risk involved in holding, and the reason for an exit. An outcome by itself tells us little about the quality of a decision.

The first edition covers 12 closed trades. Nine made money before costs, yet three losses outweighed them. Open an individual trade to review the decision or filter for losses to study what went wrong. The journal includes the complete group of closed trades from the reviewed period of one automated strategy. It excludes unrelated holdings and open positions.

## What is public

- A delayed account of completed decisions, with broad technical context and the type of exit.
- A static site renderer and a dated snapshot of the journal. The hosted journal can update separately.
- An explanation of the evidence we actually used. We found no documented role for company fundamentals or news in this first group.

The journal omits position sizes, execution prices, account information, strategy parameters and order instructions. It is a historical review, with a minimum delay of 48 hours. Outcomes are gross of costs and taxes. The group result accounts for trade sizes and does not represent a portfolio return.

**News event tagging** is a separate SwDataSci research project. Public availability is pending data licensing. No news data or API access is included.

## View the snapshot locally

Use Python 3.11 or later. No broker connection, keys or third-party libraries are needed.

```sh
python3 check.py
mkdir -p site
python3 render.py > site/index.html
cp journal.css site/
python3 -m http.server --bind 127.0.0.1 --directory site 8080
```

Open [the local page](http://127.0.0.1:8080/). Please keep trading records and personal information out of issues and pull requests.
