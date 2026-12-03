# European National Anthems | Text Analytics in Power BI

A comparative text-analytics project examining the national anthems of **the Netherlands, Belgium, Germany, and France**. Developed as part of the Post-HBO Big Data Business Analist coursework at Inholland Academy.

![Original Power BI report screenshot](assets/Dashbord-preview.png)

> **Preview:** Screenshot from the original Power BI report. The editable project files are available below.

[**Power BI report**](EuropeanAnthems.pbix) · [**PDF preview**](EuropeanAnthems.pdf) · [**Data**](data/) · [**Pig and Hive workflow**](PROCESSING_GUIDE.md)

## Business / analytical question

How do the four national anthems compare in length, lexical diversity, word length, common vocabulary, and a simple constructed measure of textual complexity?

## Report features

- KPI cards: total word occurrences, unique words, mean word length, total-to-unique ratio, longest word length, and longest word.
- Country comparisons for word counts, unique words, mean word length, and vocabulary richness.
- Frequent-word distribution and a filled map of the countries.
- A custom **Poetic Complexity Index**, calculated as mean word length × vocabulary richness. **This is a project-defined heuristic, not a validated linguistic measure of poetic quality.**

## Metrics and definitions

| Metric | Implementation in the original Power BI model |
| --- | --- |
| Total Words | `SUM(All_Words[word_count])` |
| Unique Words | `DISTINCTCOUNT(All_Words[word])` |
| Average Word Length | `AVERAGE(All_Words[word_length])` |
| Words per Unique Word | Total Words / Unique Words |
| Vocabulary Richness | Unique Words / Total Words |
| Longest Word Length | `MAX(All_Words[word_length])` |
| Poetic Complexity Index | Average Word Length × Vocabulary Richness |

**Metric interpretation:** The original Power BI measure `AVERAGE(All_Words[word_length])` is the unweighted average across word-frequency rows. The Pig/Hive scripts additionally calculate a frequency-weighted mean, `SUM(word_length * word_count) / SUM(word_count)`, representing the average across word occurrences. These are intentionally distinct measures and should not be compared as though they were identical. The source model retains Dutch internal measure names so existing report references continue to work; English visual titles are provided for portfolio presentation.

## Findings from the included CSV data

The following values were independently recalculated from the four word-frequency CSVs, not copied from the dashboard.

| Country | Word occurrences | Unique words | Weighted mean word length | Unweighted mean word length | Vocabulary richness |
| --- | ---: | ---: | ---: | ---: | ---: |
| Netherlands | 534 | 276 | 4.53 | 5.80 | 51.7% |
| Belgium | 79 | 48 | 4.34 | 4.71 | 60.8% |
| Germany | 113 | 67 | 5.27 | 5.24 | 59.3% |
| France | 307 | 199 | 5.05 | 6.07 | 64.8% |

France has the highest vocabulary-richness ratio in these supplied extracts; Germany has the highest occurrence-weighted mean word length. The Netherlands has the longest extract by token count. The ratios are sensitive to excerpt length, repeated verses, tokenization and language; these figures do not rank the literary merit of the anthems. Full-text versions and their reuse terms are not verified.

## End-to-end analytical workflow

This project connects **text processing, data preparation, semantic modeling and business intelligence reporting**. The analysis follows the transformation of national-anthem texts into comparable word-level metrics and a country-level Power BI report.

1. **Problem framing:** define comparable indicators across four national anthems and identify the limitations of cross-language comparisons.
2. **Data preparation:** structure country-specific word records and metrics into tabular datasets suitable for analysis.
3. **Big-data coursework:** work with the Hadoop ecosystem, including **Apache Pig** and **Apache Hive**, to explore transformation and querying workflows. The coursework workflow used Hadoop, Pig and Hive before the results were exported to CSV for Power BI. The repository includes Pig and Hive scripts documenting the word-level analysis; original execution logs are not included.
4. **Power Query (M):** import and combine country-level data, prepare column types and establish a consolidated analytical table.
5. **DAX and modeling:** define word-count, lexical-diversity and derived comparison measures.
6. **Visual analytics:** build an interactive country comparison using KPIs, frequency charts and geographic context.
7. **Interpretation:** explain patterns while distinguishing exploratory indicators from validated linguistic conclusions.

## Technical stack

- **Power BI Desktop** and **DAX**
- **Power Query (M)** for combining country-level word tables
- **CSV** input tables (referenced by the Power Query model)
- **Apache Hadoop, Pig and Hive** — used in the coursework processing stage; corresponding analysis scripts are available in `pig/` and `hive/`.

## Explore the project

- [Power BI report (.pbix)](EuropeanAnthems.pbix)
- [Power BI project (.pbip)](EuropeanAnthems.pbip)
- [PDF report](EuropeanAnthems.pdf)
- [Pig script](pig/anthem_analysis.pig) · [HiveQL script](hive/anthem_analysis.hql)
- [Processing guide](PROCESSING_GUIDE.md) · [CSV datasets](data/)

## How to open

1. Download or clone the repository.
2. Before opening the PBIP, run `python scripts/configure_local_sources.py` from the extracted repository in Windows (Python 3 required). This configures all four CSV sources for your local checkout without changing the model calculations. Alternatively update the four source paths manually in Power Query.
3. Open `EuropeanAnthems.pbip` in a recent Power BI Desktop version supporting PBIP / PBIR and refresh. Do not commit the resulting machine-specific paths.
4. The included `anthem-portfolio-theme.json` can be imported manually using **View → Themes → Browse for themes** if you want to refine the visual palette further.
5. Check the visuals and optionally export an updated screenshot from Power BI Desktop.

## Data and interpretation caveats

- This is a four-country educational comparison, not a representative sample of all European national anthems.
- Tokenization, text normalization, and source-text versions are not verifiable from the provided project archive alone.
- Some metrics are aggregated over the combined table; country selections change their meaning.
- Basemap place-name language may follow the Power BI map service, locale, and client settings rather than the report's English titles.
- The original PBIP retains historical machine-specific CSV source paths. The included [local setup helper](scripts/configure_local_sources.py) configures those paths in a downloaded copy; the original PBIX is unchanged.

## Repository contents

- `EuropeanAnthems.pbip` — Power BI project entry point
- `EuropeanAnthems.Report/` — editable PBIR report definition
- `EuropeanAnthems.SemanticModel/` — Power BI semantic model and DAX measures
- `anthem-portfolio-theme.json` — optional navy / gold theme
- `assets/Dashbord-preview.png` — source-derived preview photo
- `data/` — four country-specific CSV inputs
- `pig/anthem_analysis.pig` — word-frequency aggregation in Apache Pig
- `hive/anthem_analysis.hql` — Hive external tables and country metrics
- `PROCESSING_GUIDE.md` — setup, definitions and reproducibility limitations

## Source languages

The source includes HiveQL, Pig Latin and Power BI TMDL model definitions; the Python helper configures local paths. Embedded map and theme resources are not counted as analytical source code.

## Maintenance and verification

[![Portfolio file integrity](https://github.com/anton-shuleshov/european-national-anthems-analytics/actions/workflows/portfolio-integrity.yml/badge.svg)](https://github.com/anton-shuleshov/european-national-anthems-analytics/actions/workflows/portfolio-integrity.yml)

The original PBIX and editable source remain unchanged. The review checks the CSV counts and editable project structure, not execution of Hadoop/Pig/Hive or Desktop map interactions. Run `python scripts/validate_portfolio.py` for read-only file and source checks. The workflow does not execute the Power BI engine, and its status is not a guarantee of KPI correctness. Historical source files and reports have not been altered in this audit.
