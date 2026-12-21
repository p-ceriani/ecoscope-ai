# Ecoscope — evidence-led partnership intelligence

**Portfolio prototype · Paolo Ceriani · December 2026**

## Why I built this

While co-founding Nucleate Sweden, I needed a repeatable way to map the Stockholm life science ecosystem: which organisations were relevant, which had demonstrated engagement with innovation, who might be suitable as speakers or partners, and what should be verified before an introduction. This independent prototype illustrates that workflow on public sources; it is not Nucleate's internal system, a representation of its actual sponsorship pipeline, or a claim that the listed organisations want to sponsor.

## Try it in under a minute

Open `index.html` in a browser. No installation, account, API key or external scripts are required. Change the campaign objective, filter by sector, inspect the evidence supporting a prospect, examine unknowns, generate/copy an outreach template and export the shortlist.

The browser demo uses transparent, manually annotated evidence signals and deterministic outreach templates. It is intentionally **not** presented as a live LLM. The optional CLI path below connects to a real LLM.

## Architecture

1. **Evidence ingestion:** curated official public-source summaries, stable evidence IDs and links (see `data.json`). Six demonstration organisations; no private contacts or internal financial information.
2. **Qualification:** hand-coded 0–5 signal values weighted for sponsorship, speaker recruitment or partnership. This ranks relevance, not funding likelihood.
3. **Evidence brief:** sources, approach, unknowns, and a suggested professional contact route. A person reviews everything before acting.
4. **Optional LLM drafting:** pass only the supplied evidence to a language model; request structured output and reject missing or unknown source IDs. Never send outreach automatically.
5. **Export:** downloadable CSV and prospect brief.

### Qualification rubric

| Signal | Sponsor | Speaker | Partner |
|---|---:|---:|---:|
| Sector fit | 25% | 30% | 30% |
| Ecosystem engagement | 25% | 20% | 45% |
| Speaker relevance | 10% | 45% | 15% |
| Commercial relevance | 40% | 5% | 10% |

Each rating is a subjective human-coded value from 0 to 5; 0 means no useful evidence in the snapshot, 5 means compelling relevance for that dimension. The formula is `round(sum(signal × weight) / 5)`. Commercial relevance reflects public collaboration activity, not evidence of funding availability. A high score is not a forecast.

## Run locally

Requires Python 3.10+ for the CLI; the baseline uses only the standard library.

```bash
python agent.py --goal sponsor
python agent.py --goal speaker --csv shortlist.csv
python agent.py --goal partner --draft sting
python -m unittest -v
```

### Optional LLM mode

This makes a paid API call using the caller's own API credentials. Never enter an API key in the browser or commit it to GitHub. Set `OPENAI_API_KEY` securely in your local environment and choose a model available to your API account that supports Structured Outputs.

```bash
python -m pip install -r requirements.txt
python agent.py --goal partner --draft sting --llm --model YOUR_SUPPORTED_MODEL
```

The implementation uses the OpenAI Responses API and a strict JSON schema. See the [API quickstart](https://developers.openai.com/api/docs/quickstart) and [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs). The CLI validates that the returned references exist in the given evidence set; it does not prove that every factual claim is entailed by the references. Human review remains mandatory.

## Evaluation and limitations

- Seven automated tests cover scoring bounds and weight consistency, changes by goal, category filtering, and valid/missing/fabricated evidence IDs.
- The six records are a curated demonstration snapshot, checked against public source pages on 21 December 2026; sources may change. The records do not represent actual contacted organisations or sponsorship results.
- OpenAI live mode is implemented but has not been exercised against a real API key in this deliverable. The offline baseline works without an API.
- No live web search, automated prospect scraping, CRM integration, contact validation, or automated sending is implemented.
- Future work: allow new source ingestion, validate claim-to-passage entailment, compare analyst scoring with model-assisted extraction, and measure analyst time and shortlist quality against a manual baseline.

## Repository layout

- `index.html` — self-contained browser demo (including snapshot data)
- `data.json` — public evidence snapshot & manually coded rubric
- `agent.py` — reproducible qualification and optional LLM drafting CLI
- `test_agent.py` — offline unit tests
- `requirements.txt` — optional SDK dependency

Built with AI-assisted coding. The project is a prototype created for portfolio demonstration, grounded in the workflow I described from my Nucleate Sweden experience. It does not expose proprietary data or imply affiliation or endorsement.
