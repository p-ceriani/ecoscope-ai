# Ecoscope v2 — Stockholm life science partnership intelligence

**Independent portfolio prototype by Paolo Ceriani | December 2026**

## Why I built this

At Nucleate Sweden, mapping potential speakers, sponsors and partners was a recurring operational problem. We needed to locate relevant organisations, identify signs of innovation engagement, prioritise leads, find appropriate professional contact routes and prepare tailored outreach. Ecoscope is a reproducible public-data prototype inspired by that workflow, built with AI-assisted coding. It is not Nucleate's internal system, a live CRM or evidence of any organisation's current interest in sponsoring.

## Try it

Open `index.html` in a browser, or use the deployed GitHub Pages demo. Select sponsorship, speaker recruitment or ecosystem partnership, then explore the ranking, sector, geography, prior-event relationship, evidence, and unknowns. Expand **Campaign settings** to customise the event, audience and signature; edit and review the generated template before using it. Export the filtered list or an individual prospect brief.

### Dataset

140 organisations: 78 recorded as Greater Stockholm, 60 regional discovery leads needing current city/entity verification, and 2 additional Nordic-relevance organisations. A directory entry is not proof of an active local company, an investment strategy, a named decision-maker, or current sponsor interest.

Sources include the [Stockholm Science City life science map](https://ssci.se/en/life-science-map), [Lif's membership directory](https://www.lif.se/om-lif/medlemmar/), [KI Innovation incubator and alumni directory](https://www.kiinnovation.se/incubator-companies/), and individual organisations' public pages. Each record links to at least one source; directory-only prospects need further due diligence. The snapshot is curated and incomplete, not a bulk copy of the regional map or a claim to cover every company. Add or correct records in `data.json`, then run `python build_html.py` to rebuild the browser view.

Prior-event evidence comes from [Sweden's Innovation Edge](https://www.linkedin.com/posts/nucleatehq_lifescience-innovation-sweden-activity-7394008982102798337-xGwM) and [From Nobel to Nasdaq](https://www.linkedin.com/posts/nucleatehq_biotech-lifesciences-immunology-activity-7430266950896844800-3TlN). An individual's event participation is not a company endorsement or financial sponsorship. The public [Beyond panel](https://se.linkedin.com/posts/novartis-sverige_beyond-vi-beh%C3%B6ver-bli-b%C3%A4ttre-p%C3%A5-att-f%C3%B6rst%C3%A5-activity-7535976821880971264-efIM) connects Paolo with Novartis and Flemingsberg Science but is not evidence of Nucleate sponsorship. Sartorius is owner-reported and not independently confirmed. No private contact information, contract terms or internal financial data are included.

## Eight-factor qualification rubric

| Criterion | Sponsorship | Speaker | Partnership |
|---|---:|---:|---:|
| Life science relevance | 15% | 15% | 15% |
| Stockholm proximity | 10% | 10% | 10% |
| Audience fit | 15% | 15% | 15% |
| Innovation engagement | 15% | 15% | 25% |
| Potential expert contribution | 5% | 25% | 10% |
| Prior ecosystem connection | 15% | 10% | 15% |
| Public event support signal | 20% | 0% | 5% |
| Contact route quality | 5% | 10% | 5% |

Each rating is a manual judgement (0–5) or null where unavailable. Qualifying evidence is weighted and scaled to 100. Unknowns contribute zero, so a low score may reflect incomplete research, not low actual suitability. “Rubric completeness” is the sum of weights for assessed criteria, not statistical confidence. Public event support is not proof of funding availability or willingness. The ratings and discussion topics are hypotheses, not sourced factual claims or forecasts.

## Architecture

- Curated source snapshot with stable IDs and explicit location, relationship and contact uncertainties.
- Transparent goal-specific scoring, filters, source-linked evidence briefs and exports.
- Campaign-aware outreach templates with tailored sponsor, speaker and partner asks. Pharma outreach is educational, non-promotional and subject to approval.
- Optional LLM assessment and drafting, constrained to supplied evidence, with structured outputs and validated citation IDs. The browser intentionally does not call an LLM or pretend to be live.
- Human review and consent before any outreach; no automatic sending.

## Reproduce the results

Python 3.10+; offline path needs no packages or API keys.

```bash
python agent.py --goal sponsor --scope "Greater Stockholm"
python agent.py --goal speaker --category "Biotech" --csv shortlist.csv
python agent.py --goal partner --draft sting
python -m unittest -v
node test_ui.js
```

Optional LLM mode requires the OpenAI SDK, a supported model and your own API key. Calls may cost money. Never put a key into GitHub or browser code.

```bash
python -m pip install -r requirements.txt
python agent.py --goal speaker --qualify chiesi-nordic --llm --model YOUR_SUPPORTED_MODEL
python agent.py --goal partner --draft sting --llm --model YOUR_SUPPORTED_MODEL
```

See the [OpenAI API quickstart](https://developers.openai.com/api/docs/quickstart) and [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs). The assessment returns evidence-linked ratings and nulls; the code validates schema, criterion coverage, bounds and cited IDs. A valid ID does not guarantee that the source entails the claim. Model outputs are unreviewed and never overwrite manual ratings automatically.

## Test status & limitations

Eleven unit tests passed (dataset integrity, scoring, filters, unknowns, prior relationships and citation validation). JavaScript syntax and simulated DOM render/filter checks passed. The previous deployed UI has been observed working by the portfolio owner; v2 has not yet been visually tested in a live browser. Optional API modes are implemented but not exercised with a real API key. No claims are made about prediction accuracy, conversion rates, time saved or sponsor acceptance.

Future: incremental source search and ingestion, current company-status checks, analyst-verified evidence extraction, a real contact permission/consent process, comparison of human vs. model ranking, and measuring outreach outcomes.

## Files

- `index.html`: standalone browser demo with embedded data/configuration.
- `data.json`: curated records and evidence.
- `config.json`: objective weights, labels and default campaign.
- `agent.py`: Python baseline and optional model assessment/drafting.
- `build_html.py` + `template.html`: regenerate demo after updating data.
- `build_data.py`: reproducible curated snapshot generator.
- `prospects.csv`: complete sponsorship-ranked export.
- `test_agent.py` + `test_ui.js`: offline validation.
