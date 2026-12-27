"""Build a static journal from an intentionally small public document."""
import datetime as dt
import json
from pathlib import Path
import re
import sys

HERE=Path(__file__).resolve().parent
SITE='https://poker.caeluminvest.com/'
CODE='https://github.com/swdatasci/poker-based-stock-analysis'
READS={
  'modest': 'The first rally was modest. After the pullback, buying started to return. A recovery looked possible, but the initial demand was thin.',
  'firm': 'Buyers made a clear early push. The stock gave up that gain, then selling eased. The trade depended on buyers returning before the decline deepened.',
  'strong': 'A strong early advance gave way to a sharp reversal. Signs of stabilization supported a rebound attempt. A second wave of selling was the main risk.'
}
def require(ok):
    if not ok: raise ValueError('Outside the public journal format')
def date(text):
    day=dt.date.fromisoformat(text)
    require(str(day)==text)
    return day
def validate(doc):
    require(type(doc)==dict and set(doc)=={'through','gross','hands'})
    end=date(doc['through'])
    hands=doc['hands']
    require(isinstance(hands,list) and 0<len(hands)<=10000 and doc['gross'] in ('positive','negative','flat'))
    seen=set()
    for row in hands:
        require(type(row)==dict and set(row)=={'symbol','opened','closed','read','exit','result'})
        require(re.fullmatch('[A-Z]{1,5}',row['symbol']) and row['read'] in READS)
        require(date(row['opened'])<=date(row['closed'])<=end and row['exit'] in ('target','stop'))
        require(row['result'] in ('gain','loss','flat'))
        key=(row['opened'],row['symbol'])
        require(key not in seen)
        seen.add(key)
    return sorted(hands,key=lambda r:(r['closed'],r['opened'],r['symbol']),reverse=True)
def label(text):
    return date(text).strftime('%b %-d, %Y')
def hand(r):
    held=date(r['closed'])-date(r['opened'])
    if not held.days:
        when='Same session'
        time='The trade resolved before the session ended.'
    else:
        when=f"{held.days} night{'s' if held.days!=1 else ''}"
        time='The first session ended without an exit. The position stayed open overnight, exposed to a gap at the next open.'
    exit_text=('The price recovered to the planned exit. The position closed there, giving up any further upside.'
        if r['exit']=='target' else 'The rebound failed. A protective stop closed the position as selling continued.')
    return f"""<details class="hand {r['result']}">
<summary><b>{r['symbol']}</b><span>{label(r['closed'])}</span><span>{when}</span><strong>{r['result'].title()}</strong><i aria-hidden="true"></i></summary>
<div class="story"><div><small>Entry · {label(r['opened'])}</small><p>{READS[r['read']]}</p></div>
<div><small>Hold · {when}</small><p>{time}</p></div>
<div><small>Exit · {r['exit'].title()}</small><p>{exit_text}</p></div></div></details>"""
def render(doc):
    rows=validate(doc)
    wins=sum(r['result']=='gain' for r in rows)
    losses=sum(r['result']=='loss' for r in rows)
    observation=('The losses outweighed the gains.' if doc['gross']=='negative' else
                 'The gains outweighed the losses.' if doc['gross']=='positive' else 'Gains and losses balanced out.')
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>After the Close · Poker-based stock analysis by SwDataSci</title>
<meta name="description" content="A delayed stock trade journal from SwDataSci. Review the evidence, the risk and how each completed trade ended.">
<link rel="canonical" href="{SITE}"><link rel="stylesheet" href="/journal.css"></head>
<body><header><nav><a class="brand" href="/"><span aria-hidden="true">♠</span> SwDataSci</a>
<a href="#journal">Journal</a><a href="#method">Method</a><a href="{CODE}">GitHub ↗</a></nav></header>
<main><section class="hero"><div><small>Market research &nbsp; / &nbsp; Poker-based stock analysis</small>
<h1>After the Close</h1><p>What did we know going in? What could go wrong? Review the reasoning behind each trade, then see how it played out.</p></div>
<aside><small>Closed trades · Gross results</small>
<div class="stats"><div>{len(rows)}<span>Trades</span></div><div>{wins}<span>Gains</span></div><div>{losses}<span>Losses</span></div></div>
<p>{observation} A win count alone misses the size of each loss.</p></aside></section>
<section id="journal"><small>Long positions &nbsp; / &nbsp; Technical evidence</small><h2>Trade journal</h2>
<p>Closed from {label(rows[-1]['closed'])} through {label(doc['through'])}. Open a row for the entry, hold and exit.</p>
<div class="filter"><input checked type="radio" id="all" name="pick"><label for="all">All trades</label>
<input type="radio" name="pick" id="gain"><label for="gain">Gains</label>
<input type="radio" name="pick" id="loss"><label for="loss">Losses</label></div>
<div class="columns"><span>Stock</span><span>Closed</span><span>Held</span><span>Result</span></div>
{''.join(hand(r) for r in rows)}</section>
<section id="method"><div><small>Method</small><h2>Why poker?</h2>
<p>A sound decision can lose. A poor one can pay off. We separate the evidence available at entry from what happened after it. A stop records a decision to leave the trade when the risk became too high.</p>
<p>These are retrospective summaries of completed trades in one automated strategy. Entries use recorded technical observations. No company fundamentals or news were documented as inputs to these decisions.</p></div>
<div><small>Scope</small><h2>What we show</h2>
<p>We check entries and exits against fills. Results describe gross price changes before fees and taxes. The group outcome accounts for position size. It excludes open positions and unrelated trades. It is not a portfolio return.</p>
<p>Publication is delayed by at least 48 hours. We omit trading rules, sizes and execution prices. Historical research only. No trade alerts or personalized advice.</p>
<p><b>News event tagging</b> is a separate research project. Public access is pending data licensing. No news feed is offered here.</p></div></section>
<footer>SwDataSci &nbsp; · &nbsp; <a href="{CODE}">Journal source on GitHub ↗</a></footer></main></body></html>"""
if __name__=='__main__':
    print(render(json.loads((HERE/'hands.json').read_text())))
