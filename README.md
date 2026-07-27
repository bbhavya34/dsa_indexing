# CrawlStruct

CrawlStruct is a focused data structures and algorithms learning platform built
with Django and SQLite. It combines a small web search engine with an
interactive DSA reference library.

The search engine crawls relevant Wikipedia pages, creates a TF-IDF inverted
index, calculates PageRank, and returns ranked results with live source links.
The DSA Library provides explanations, complexity analysis, implementations,
practice questions, and a browser-based code editor.

## Features

### DSA Search Engine

- Bounded crawler restricted to DSA-related Wikipedia pages
- TF-IDF relevance scoring
- PageRank-based authority weighting
- Search snippets centered around matching terms
- Direct links to live source pages
- SQLite-backed pages, links, terms, and postings

### DSA Library

- Focused foundational DSA topics
- One-to-two paragraph explanations
- Time and space complexity summaries
- C++, Java, and Python reference implementations
- Copyable and downloadable code
- Editable code workspace with automatic local draft saving
- Relevant live LeetCode practice links
- Topics remain hidden until the user searches

The local editor is a preparation workspace rather than a code-execution
sandbox. Use the **Open, run & submit** links to test and submit solutions with
LeetCode's judge.

## Technology

- Python 3.12+
- Django 5.2+
- SQLite
- Requests
- Beautiful Soup
- HTML, CSS, and vanilla JavaScript

## Quick Start

Clone or open the project directory, then create and activate a virtual
environment.

### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Apply the database migrations:

```powershell
python manage.py migrate
```

Populate the search index:

```powershell
python manage.py refresh_dsa_index --max-pages 40 --reset
```

Start the development server:

```powershell
python manage.py runserver
```

Open:

- Search Engine: <http://127.0.0.1:8000/>
- DSA Library: <http://127.0.0.1:8000/library/>
- Health Endpoint: <http://127.0.0.1:8000/health/>

To use a different port:

```powershell
python manage.py runserver 8084
```

## Environment Configuration

The project reads an optional `.env` file from the repository root.

| Variable | Default | Purpose |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Development-only key | Django signing key |
| `DJANGO_DEBUG` | `true` | Enables or disables debug mode |
| `DJANGO_ALLOWED_HOSTS` | `127.0.0.1,localhost` | Comma-separated allowed hosts |
| `SQLITE_DB_PATH` | `db.sqlite3` | SQLite database location |

Relative SQLite paths are resolved from the project root. An absolute path can
also be used:

```powershell
$env:SQLITE_DB_PATH = "C:\data\crawlstruct.sqlite3"
```

## Management Commands

### Crawl and rebuild everything

```powershell
python manage.py refresh_dsa_index --max-pages 100 --reset
```

`--max-pages` must be between 1 and 2000. `--reset` replaces the existing
crawled pages before rebuilding the index.

### Crawl without rebuilding the index

```powershell
python manage.py crawl_dsa --max-pages 100 --reset
```

### Rebuild from pages already stored in SQLite

```powershell
python manage.py build_search_index
```

## How Search Works

1. The crawler starts from a small set of DSA seed pages.
2. URLs are normalized and filtered to DSA-related Wikipedia articles.
3. Page content and outgoing links are stored in SQLite.
4. Text is tokenized and converted into terms and postings.
5. TF-IDF measures query relevance.
6. PageRank measures link authority.
7. Matching pages are ranked using both relevance and PageRank.

Multi-word queries currently require every normalized query term to be present.
If a query produces no results, try a shorter or more general phrase.

Example searches:

- `binary tree`
- `hash table`
- `graph traversal`
- `search algorithm`
- `dynamic array`

## Project Structure

```text
.
├── dsa_search/                 # Django settings and root URL configuration
├── engine/
│   ├── crawler.py              # Wikipedia crawler and URL filtering
│   ├── library.py              # DSA lessons, code, and practice links
│   ├── models.py               # Page, Link, Term, and Posting models
│   ├── services.py             # Indexing, PageRank, snippets, and search
│   ├── views.py                # Search, library, and health views
│   └── management/commands/    # Crawl and index commands
├── templates/engine/home.html  # Dashboard interface and code editor
├── manage.py
├── requirements.txt
└── db.sqlite3                  # Local database after migration
```

## Routes

| Route | Description |
| --- | --- |
| `/` | Search Engine landing page |
| `/search/?q=...` | Ranked search results |
| `/library/` | DSA Library |
| `/library/?q=...` | Matching library topics |
| `/health/` | JSON index status |
| `/admin/` | Django administration |

Example health response:

```json
{
  "status": "ok",
  "pages": 39,
  "terms": 4842
}
```

## Validation

Run Django checks and the test suite:

```powershell
python manage.py check
python manage.py test
```

The tests cover tokenization, snippets, crawler URL filtering, PageRank
dangling nodes, library content completeness, live-link rendering, and the
hidden-until-search library behavior.

## Troubleshooting

### `no such table: engine_page`

Apply migrations before starting the server:

```powershell
python manage.py migrate
```

### Search shows zero indexed pages

Populate or rebuild the index:

```powershell
python manage.py refresh_dsa_index --max-pages 40 --reset
```

The crawler requires internet access to retrieve Wikipedia pages.

### Existing pages but no search terms

Rebuild the TF-IDF index:

```powershell
python manage.py build_search_index
```

### Editor drafts

Editor drafts are stored in the browser's local storage. They are not uploaded
to the Django server. Clearing browser site data removes the saved drafts.

## Responsible Crawling

The crawler is intentionally bounded and sends a descriptive user agent. Keep
page limits reasonable and avoid repeatedly resetting large crawls.
