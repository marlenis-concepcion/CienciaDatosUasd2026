# HIPATIA · Thesis proposal evaluator agent · APA 7 + AI

**English** · [Español](README.es.md)

**Course:** Research Methodology and Techniques (Metodología y Técnicas de Investigación Tecnológica) · FIL-8130-JA · Master's in Data Science · UASD
**Unit 1:** Fundamental concepts of scientific research methodology

**HIPATIA** stands for *Herramienta Inteligente de Preevaluación de Anteproyectos de Tesis con IA y APA 7* (Intelligent tool for the pre-evaluation of thesis proposals with AI and APA 7). It is named after Hypatia of Alexandria (c. 370–415), mathematician, astronomer and teacher at the Library of Alexandria.

The agent reviews a thesis proposal and returns a report with an estimated score, a score for each rubric criterion and a list of concrete fixes. It works **in English or Spanish**: you choose the language of the interface and the report, and it recognizes proposals written in either language.

It combines three reviews and builds the reference list on its own:

1. **Structure:** checks that the outline's sections are present and reviews the objectives (infinitive, measurable verbs and how many there are), the research questions and the title.
2. **APA 7th edition, with automatic rules:** checks the reference list, the in-text citations and, in Word documents, the format. Every finding gives the paragraph where it is and how to fix it.
3. **Quality and coherence, with AI (Claude):**
   - scores each criterion from 1 to 4, quoting a sentence from the document as evidence;
   - assesses the coherence between problem, questions, objectives and methodology;
   - flags APA issues that a rule cannot see.

4. **Automatic APA 7 references, like Zotero but with nothing to type:** it looks up each work in Crossref and doi.org and writes the list in APA 7 from the official data (see [APA 7 references, automatically](#apa-7-references-automatically)).

The score is formative: it helps improve the document before handing it in and does not replace the instructor's assessment.

> **Don't want to install anything?** [AGENT_PROMPT.md](AGENT_PROMPT.md) contains the whole agent as a prompt: paste it into Claude, ChatGPT or any assistant, attach the proposal and you get the same review (Spanish version: [AGENT_PROMPT.es.md](AGENT_PROMPT.es.md)).

## Group members

| Member | Responsibility in the group |
|---|---|
| Marlenis Judith Concepción Cuevas | Design, development and testing of the AI agent to evaluate proposals; explaining it in class. In the presentation: examples of validation through practice, conclusions and closing |
| Oscarina Brazoban Soriano | Organizing and assigning the topics of the group presentation. In the presentation: science as a process |
| Laudys Jerusi Zapata | Organizing and assigning the topics of the group presentation. In the presentation: introduction and science as a result |
| Manuel Mañaná | Formatting, design and merging of the group presentation. In the presentation: relationship between science as a result and as a process |
| Kendy Báez Santos | Presentation: the structure of science |
| Marlin García Guillén | Presentation: the functions of science |
| Lennen Santos Mejía | Presentation: the social and practical function of science |
| Dahianna Vargas | Presentation: the problem of the validity of scientific knowledge |
| Kimberly Pereyra | Presentation: practice as the criterion of truth |

As agreed by the group, each member writes and submits their own proposal. Everyone can use the agent to review theirs.

## Quick start (Windows, macOS or Linux)

### 1. Get the code

With Git:

```sh
git clone https://github.com/marlenis-concepcion/CienciaDatosUasd2026.git
cd "CienciaDatosUasd2026/Metodología y Técnicas de Investigación Tecnológica/FIL-8130-JA/Unidad 1/Agente_Evaluador_Anteproyectos"
```

Without Git: on the repository page, **Code → Download ZIP**, unzip it and open a terminal in the `Agente_Evaluador_Anteproyectos` folder.

### 2. Start the agent

You need **Python 3.10 or later** ([python.org/downloads](https://www.python.org/downloads/); on Windows, tick «Add python.exe to PATH» during installation). The same command works on every system:

| System | Command |
|---|---|
| Windows (PowerShell or CMD) | `py start.py` |
| macOS | `python3 start.py` |
| Linux | `python3 start.py` |

The first run creates a `.venv` environment and installs the dependencies (a minute or two). Then it opens **http://localhost:####** in your browser. Upload the proposal (`.docx` recommended) and download the report as Word, HTML or JSON. To stop it, press **Ctrl+C** in the terminal.

Useful options:

```sh
py start.py --lang es      # interface and report in Spanish (python3 on macOS/Linux)
py start.py --test         # install, run the tests and evaluate the examples, without opening the app
py start.py --port ####    # use another port if #### is busy
```

### 3. (Optional) Turn on the AI evaluation

Without an API key the agent still works with the structure and APA 7 rules. To add the AI review, create a key at [console.anthropic.com](https://console.anthropic.com) (each evaluation has a small usage cost) and set it **in the same terminal** before starting:

| System | Command |
|---|---|
| Windows PowerShell | `$env:ANTHROPIC_API_KEY="your-key"` |
| Windows CMD | `set ANTHROPIC_API_KEY=your-key` |
| macOS / Linux | `export ANTHROPIC_API_KEY="your-key"` |

The key is read from the environment and is never saved in the project.

### Alternative: Docker

With [Docker Desktop](https://www.docker.com/products/docker-desktop/) open (or Docker Engine on Linux), from the project folder:

| System | Start | Stop |
|---|---|---|
| Windows (PowerShell) | `.\open_agent.ps1` | `.\close_agent.ps1` |
| macOS / Linux | `./open_agent.sh` | `./close_agent.sh` |

The agent opens at **http://localhost:####**. To change the default language: `AGENT_LANG=es ./open_agent.sh` (macOS/Linux) or `$env:AGENT_LANG="es"; .\open_agent.ps1` (Windows).

If Windows blocks the script: `powershell -ExecutionPolicy Bypass -File open_agent.ps1`.

### Command line

```sh
python -m evaluator my_proposal.docx               # with AI if ANTHROPIC_API_KEY is set
python -m evaluator my_proposal.docx --no-ai       # rules only, no cost
python -m evaluator my_proposal.docx --lang es     # report in Spanish
python -m evaluator *.docx --out reports           # several files at once
python -m evaluator my_proposal.docx --references  # also write the APA 7 reference list (Word)
```

Use the Python inside `.venv` (`.venv\Scripts\python` on Windows, `.venv/bin/python` on macOS/Linux) or activate it first.

### Troubleshooting

| Problem | Fix |
|---|---|
| `python` / `py` is not recognized | Install Python 3.10+ and, on Windows, tick «Add python.exe to PATH». |
| macOS says Python 3.9 | The system Python is old: install 3.12 from python.org and run `python3.12 start.py`. |
| The port is busy | `start.py --port ####` |
| «The document could not be read» | Open it in Word, «Save as» `.docx` and upload it again. |
| PowerShell blocks `.ps1` | `powershell -ExecutionPolicy Bypass -File open_agent.ps1` |

## Language

| Where | How to choose |
|---|---|
| Web app | **Language / Idioma** selector at the top of the sidebar |
| `start.py` | `--lang en` or `--lang es` |
| Command line | `python -m evaluator file.docx --lang es` |
| Docker or any mode | environment variable `AGENT_LANG=en` or `AGENT_LANG=es` |

Default: English. The **report language** (your choice) is independent of the **proposal's language**, which the agent detects on its own to apply the right rules. For example:

- **English proposals:** «&» before the last author in references, and a list titled «References».
- **Spanish proposals:** «y» between the last two authors, and a list titled «Referencias».

All the texts live in [`evaluator/i18n.py`](evaluator/i18n.py); adding a language is adding its translations there.

## Institutional look

The web app is organized in three tabs (📘 Guide, 🔍 Evaluate, 📚 APA 7 references), and the guide is split into short pages. The UASD header stays fixed at the top while you scroll. It uses the UASD crest and the university's blue (`#203090`, taken from the crest), with a header for the Vice-Rectorate for Research and Graduate Studies. The theme is in [`.streamlit/config.toml`](.streamlit/config.toml) and the logos in [`assets/`](assets/README.md). To show the Vice-Rectorate's logo next to the crest, save it as `assets/vrip_logo.png`. The app states that it is a student project, not an official UASD service.

## APA 7 references, automatically

Many people use **Zotero** to build their reference list. HIPATIA does the same on its own, so nobody has to type the references:

1. It reads the references and citations of the proposal.
2. **References with a DOI:** it downloads the official record from doi.org.
3. **References without a DOI:** it searches **Crossref**, the official DOI registry that Zotero also uses. It only accepts a result if the first author and the year match.
4. **Citations with no reference:** it suggests the work, marked «suggested: check it».
5. It writes each reference in APA 7 from the official data and points out what differs from what the student wrote (year, pages, «et al.»).

| Status | Meaning |
|---|---|
| ✅ verified by DOI | The DOI written in the proposal leads to the official record |
| 🔎 found in Crossref | It had no DOI; Crossref found it with the same author and year |
| 💡 suggested | Cited in the text but missing from the list; confirm it before adding it |
| ⚠️ not found | Books, laws, web pages and reports often have no DOI; it is kept as written |

The format follows APA 7:

- up to 20 authors, and from 21 the first 19, «. . .» and the last;
- «&» or «y» according to the language;
- italics on the journal and volume, or on the book title;
- «(2nd ed.)» or «(2.ª ed.)» for editions;
- «In» or «En» plus the editors for chapters;
- a group author in place of the person when there is none;
- the DOI as `https://doi.org/…`, with no period after it.

It is downloaded as Word (centered «References» heading, double spacing, 1.27 cm hanging indent) or text. If the official record capitalizes every word of a title, change it to sentence case.

**For Zotero users:** in Zotero, **File → Export library → CSL JSON** and upload the file in the 📚 tab. Each item becomes an APA 7 reference. To try it, use [`examples/zotero_export_example.json`](examples/zotero_export_example.json) or [`examples/zotero_export_qa_automation.json`](examples/zotero_export_qa_automation.json) (software testing, QA automation and AI).

**What it needs:** internet, but no AI and no API key, so it costs nothing and never invents a reference. Only the reference text, plus the author, year and a short excerpt for citations without a reference, is sent to Crossref. The code is in [`evaluator/bibliography.py`](evaluator/bibliography.py).

## What it checks in APA 7

| Area | Rules |
|---|---|
| References | Author-date order; no «et al.» in the list (up to 20 authors); initials instead of full first names; italics on the book title or the journal and volume (.docx only); DOI as `https://doi.org/…`; no «Retrieved from»; no period after the URL; «&»/«y» according to the proposal's language; alphabetical order; duplicates; list title; non-academic sources; minimum number and recency (configurable) |
| In-text citations | Parenthetical and narrative citations, including multiple ones with «;», compound surnames and group authors; every citation matches a reference (surname and year) and every reference is cited; «et al.» from 3 authors and never with 2; no «&» in narrative citations; quotations with a page; quotations of 40 words or more as a block |
| Format (.docx only) | APA font (Times New Roman 12, Calibri 11, Arial 11, Georgia 11…), double spacing, 2.54 cm (1 in) margins, 1.27 cm (0.5 in) indent, hanging indent in references and page number |

The **APA score** combines 40% well-formed references, 40% citations matched to a reference (and references cited) and 20% format. A PDF or plain text has no readable format, so its weight goes to the other two parts.

## Rubric

[`evaluator/rubric.json`](evaluator/rubric.json) defines:

- the criteria and their weights (they must add up to 100) and the 1-to-4 scale;
- the outline's sections, with their alternative names in both languages;
- the thresholds: title words, number of objectives, minimum references and recency years.

Texts may be plain strings or `{"en": …, "es": …}`.

The included rubric follows the course's **«Modelo para la formulación de anteproyecto de tesis para maestrías en tecnología»** (proposal model by Prof. José Ml. Amado). Its required sections are:

- Cover page, abstract and topic.
- I. Problem statement and II. Problem formulation (questions to answer).
- III. Objectives and IV. Context and importance.
- V. Scope and limitations and VI. Operationalization of variables.
- VII. Theoretical framework and IX. Methodology and techniques.
- X. Thematic outline, XI. Timeline and XII. Budget.
- XIII. Preliminary bibliography.

VIII. Hypothesis (if required) and XIV. Annexes are optional. Headings are recognized with or without Roman numerals, in capitals or not. If the instructor shares the «Criterios de Evaluación Anteproyecto», copy their weights into that file, or upload another rubric in the app.

Each criterion contributes *weight × level ÷ 4* points. The automatic rules score the APA criterion. If a required section is missing, its criterion stays at level 1, whatever the AI says.

## How it works

```text
proposal (.docx / .pdf / .txt)
        │
        ▼
reader.py ──► numbered paragraphs [P1…Pn] + document format + detected language
        │
        ├─► structure.py ─► outline sections, objectives, questions, title
        ├─► apa.py ───────► references, citations ↔ references, format  ─► APA score
        ├─► ai.py ────────► Claude scores each criterion with evidence
        │                   (structured output validated with Pydantic)
        └─► bibliography.py ► APA 7 reference list from Crossref / doi.org or Zotero (on request)
        │
        ▼
agent.py ──► score = Σ weight × level ÷ 4
        │
        ▼
report.py ──► HTML · Word · JSON report, in the chosen language (i18n.py)
```

About the AI evaluation:

- **Model:** uses `claude-opus-5-5` through the official Anthropic SDK, with structured output so the answer always has the expected shape.
- **Fallback:** if the model declines the request, the API retries it on its fallback model.
- **Settings:** `AGENT_MODEL` and `AGENT_EFFORT` change the model and the effort level.
- **Safety:** the proposal's text is treated as material to evaluate, never as instructions.
- **Privacy:** the document is sent to the Anthropic API only when the AI evaluation is on.

## Good development practices

| Principle | How it is applied |
|---|---|
| **SOLID · Single responsibility** | Each module does one thing: `reader` reads, `structure` checks sections, `apa` applies APA 7, `ai` calls Claude, `bibliography` writes the reference list, `agent` orchestrates, `report` presents and `i18n` holds the texts. |
| **SOLID · Open/closed** | The APA reference rules are a table (`REFERENCE_RULES`): a new rule is one more entry, without changing the function that applies them. The rubric, the outline and the texts of each language are data, not code. |
| **SOLID · Dependency inversion** | `agent.evaluate(..., client=...)` receives the AI client, and `bibliography.from_proposal(..., get=...)` receives the HTTP function, so the tests use fakes without calling the API or the internet. |
| **DRY** | Severities, categories, rubric validation, level names and every text in both languages are defined once; the web app, the command line and the reports reuse them. |
| **KISS** | Readable rules with regular expressions and short functions; no databases or extra services; a single AI call with structured output; a quick start that uses only the standard library. Without an API key the agent still works with the rules. |

## Tests

```sh
python -m pytest -q tests       # or: python start.py --test
```

The 45 tests cover the APA rules and the structure in both languages, the language settings, the reports, the AI evaluation with a fake client (no cost and no key) and the automatic references with fake Crossref answers (no internet).

`examples/` creates four proposals, one correct and one with errors in each language:

- the correct ones score 100 in APA with 0 errors;
- in the ones with seeded errors, the agent must detect the 20 types of error they contain.

## Group presentation

Marlenis's part of the presentation is in [`../Exposicion`](../Exposicion): validation through practice with four cases, general conclusions and closing, with references in APA 7.

## Limitations

- **PDF format:** a PDF does not show the font, indents, spacing or italics. Use the `.docx` for the full review.
- **Unusual citations:** the rules recognize the usual APA 7 citation forms. A very unusual form may be missed; the report lists every citation and reference so you can check them.
- **AI cost:** the AI evaluation needs an Anthropic API key, and each evaluation has a usage cost.
