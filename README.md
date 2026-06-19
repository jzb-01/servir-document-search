# SERVIR Search Engine

> A full-text search engine that automatically collects, indexes, and retrieves SERVIR resolutions and technical reports using SQLite FTS5 and BM25 relevance ranking.

---

**Key Features:** Full-text search · BM25 relevance ranking · Phrase queries · Boolean operators · Accent-insensitive matching · Automatic PDF ingestion

## 🚀 Live Demo & Visuals

- **Application Link:** https://servir-document-search.streamlit.app/

## 🧪 Suggested Searches

> **Note:** The indexed documents are written in Spanish. Searches should be performed using Spanish terms.

Try searching for:

- `procedimiento disciplinario`
- `sancion`
- `hostigamiento sexual`
- `destitucion`
- `servidor publico`
- `negligencia`
- `licencia`
- `vacaciones`
- `compensacion`
- `responsabilidad administrativa`

You can also experiment with phrase and Boolean searches:

```text
"procedimiento disciplinario"
```

```text
sancion OR amonestacion
```

```text
hostigamiento AND sexual
```

### App Preview

|           Home Page           |                Search Results                |
| :---------------------------: | :------------------------------------------: |
| ![Home Page](assets/home.png) | ![Search Results](assets/search_results.png) |

### System Architecture

![Architecture Diagram](assets/architecture.png)

---

## 📑 Overview & Core Capabilities

Searching through administrative resolutions and technical reports can be time-consuming when information is distributed across hundreds of unindexed PDF files. This project automates the entire lifecycle—from document acquisition to context-aware querying.

### 📊 Project Scale

At the time of writing, the search index contains **600 SERVIR documents**, including administrative resolutions and technical reports collected directly from official public sources.

The resulting SQLite database contains **more than 18 million searchable characters** and is optimized for fast retrieval through SQLite FTS5 indexing and BM25 relevance ranking.

### System Capabilities

- **Full-Text Search:** Supports multi-term queries, exact phrase matching (`"..."`), and Boolean logical operators (`AND`, `OR`).
- **Linguistic Normalization:** Accent-insensitive and case-insensitive matching ensures you find terms like `sanción` even if you type `sancion`.
- **Relevance Ranking:** Uses SQLite FTS5's BM25 ranking algorithm to prioritize and surface the most contextually relevant documents first.
- **Context-Aware Snippets:** Automatically extracts and highlights matching search terms in a preview window before opening the source file.
- **Pagination & Filtering:** Seamless navigation through extensive document search results.

---

## 🛠️ Technology Stack

| Layer                | Technologies & Libraries Used               |
| :------------------- | :------------------------------------------ |
| **Frontend UI**      | Streamlit                                   |
| **Backend & Search** | Python, SQLite (FTS5 Extension), SQLAlchemy |
| **Data Ingestion**   | Requests, BeautifulSoup4, pdfplumber        |

---

## 🏗️ System Architecture & Data Flow

### The Data Pipeline

```text
SERVIR Website
       ↓
Scraper (Requests + BeautifulSoup)
       ↓
PDF Extraction (pdfplumber)
       ↓
Text Normalization (Lowercase & Accent Stripping)
       ↓
SQLite + FTS5 Index (BM25 Ranking)
       ↓
Search Engine & Query Parser
       ↓
Streamlit UI

```

### Database Schema Design

Each document is stored with metadata alongside its searchable content inside an SQLite database.

#### `documents` Table

| Field                | Type      | Description                                                  |
| -------------------- | --------- | ------------------------------------------------------------ |
| `id`                 | `INTEGER` | Primary key identifier.                                      |
| `doc_type`           | `VARCHAR` | Document category (resolution or report).                    |
| `title`              | `VARCHAR` | Official title of the document.                              |
| `link`               | `VARCHAR` | Source URL to the original PDF asset.                        |
| `content`            | `TEXT`    | Raw extracted text used for rendering context snippets.      |
| `normalized_content` | `TEXT`    | Lowercased, stripped-accent text optimized for FTS5 queries. |

#### Full-Text Search Index

The application uses an SQLite FTS5 virtual table synchronized with the main documents table to provide fast full-text search and BM25 relevance ranking.

---

## 🔍 Search Query Examples & Design

The custom query parser converts standard user inputs into structured, valid FTS5 expressions.

| Search Type            | User Input Example              | Backend FTS5 Interpretation       | Behavior                                                  |
| ---------------------- | ------------------------------- | --------------------------------- | --------------------------------------------------------- |
| **Standard Search**    | `procedimiento disciplinario`   | `procedimiento AND disciplinario` | Finds documents containing both terms anywhere.           |
| **Phrase Search**      | `"procedimiento disciplinario"` | `"procedimiento disciplinario"`   | Finds documents containing the exact phrase sequence.     |
| **Boolean Search**     | `sancion OR amonestacion`       | `sancion OR amonestacion`         | Evaluates logical queries to find either term.            |
| **Accent-Insensitive** | `sancion`                       | `sancion` (matches `sanción`)     | Allows natural typing without worrying about orthography. |

---

## 📂 Project Structure

```text
servir-document-search/
├── assets/
│   ├── architecture.png        # System architecture diagram
│   ├── home.png                # Home page screenshot
│   └── search_results.png      # Search results screenshot
│
├── db/
│   ├── connection.py           # SQLAlchemy engine and session setup
│   ├── models.py               # Declarative database models
│   └── repository.py           # Database access and persistence layer
│
├── instance/
│   └── documents.db            # SQLite database containing indexed documents
│
├── scrapper/
│   ├── scrapper.py             # Scraping orchestration and workflow
│   ├── http.py                 # HTTP request handling
│   ├── parser.py               # HTML parsing and document discovery
│   └── pdf.py                  # PDF text extraction via pdfplumber
│
├── search/
│   ├── engine.py               # FTS5 search execution and BM25 ranking
│   ├── query_parser.py         # Query normalization and FTS5 syntax generation
│   └── snippets.py             # Snippet generation and match highlighting
│
├── utils/
│   └── text.py                 # Text normalization utility
│
├── .gitignore                  # Git ignore rules
├── LICENSE                     # MIT license
├── README.md                   # Project documentation
├── app.py                      # Main Streamlit application entry point
├── config.py                   # Project configuration values and settings
├── create_db.py                # Database initialization and indexing script
└── requirements.txt            # Python dependencies
```

---

## ⚙️ Installation & Setup

Follow these steps to clone the project, configure dependencies, and run the interface locally.

```bash
git clone https://github.com/jzb-01/servir-document-search.git
cd servir-document-search

python -m venv venv

# Linux/macOS
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

Once running, open your web browser and navigate to: `http://localhost:8501`

---

## 💡 Technical Challenges

- **Building the Search Parser Engine:** Crafting a custom search experience that successfully integrates multi-term inputs, literal phrases, boolean evaluations, and automated relevance ranking without relying on bloated external dependencies.
- **Accent-Insensitive String Mapping:** Implementing clean full-text searches across text in Spanish. The engine strips accents to ensure high query recall, but the application must still preserve and display the original properly accented snippets in the final UI.
- **PDF Extraction Pipelines:** Managing large-scale text extractions from diverse administrative PDFs. The scraper must consistently clean unstructured formatting, bypass non-semantic document artifacts, and store text records in the database.

---

## 🧠 What I Learned

Through designing and developing this project, I gained practical, hands-on experience in:

- **Information Retrieval Concepts:** Building document indexing and retrieval systems using full-text search techniques.
- **Advanced Database Querying:** Working directly with SQLite FTS5 configuration blocks and parsing complex user input into clean SQL logical instructions.
- **Relevance Scoring:** Using BM25 ranking to prioritize documents that are most relevant to a user's query (The ones with most matches).
- **Web Scrapers & Document Extraction:** Constructing data extraction pipelines using Python (`Requests`, `BeautifulSoup4`) and PDF processing tools (`pdfplumber`).
- **UI Prototyping:** Structuring an accessible and interactive data-filtering dashboard with **Streamlit**.

---

## 📌 Potential Enhancements

- **Advanced Filtering:** Allow users to narrow down query records by publication date ranges or issuing departments.
- **Incremental Updates:** Refactor the scraper engine to detect newly added documents without wiping and rebuilding the entire index.
- **Semantic Vector Search:** Incorporate sentence-transformer embeddings alongside BM25 to support conceptual and contextual query matches.
- **Search Analytics:** Log anonymous search trends to detect commonly queried terms and missing documents.
- **Data Portability:** Add export buttons allowing users to download their results in CSV or PDF formats.

---

## 📄 License & Author

- **License:** Distributed under the MIT License. See `LICENSE` for details.
- **Author:** Jordan Zarate
- **Repository:** https://github.com/jzb-01/servir-document-search
