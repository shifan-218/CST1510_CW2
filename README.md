<div align="center">

# Data Insights

**A Streamlit app for exploring, charting and managing country-level COVID-19 data.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)
<img src="docs\screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

Raw figures for more than 200 countries are hard to compare by eye. This app lets registered users search, sort, chart and edit them, and ask an AI assistant questions about them. The data is COVID-19 cases, deaths and population by country and continent, from the [disease.sh API](https://disease.sh/v3/covid-19/countries).

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – add, view, update and delete records
- **Data page** – search by column and sort the table
- **Dashboard** – filters, headline metrics and charts
- **Manage page** – add a row, edit a value or delete a row
- **AI chat page** – questions about the data, answered by Groq (OpenAI is also supported)
- **External data** – fetched from the disease.sh API and loaded from CSV
- **Custom theme** – charcoal with emerald accents,neon, and a clock on the home page

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11+ |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq API (`openai/gpt-oss-20b`) through the `openai` library |
| Testing | pytest |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/shifan-218/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

Running `load_data.py` again replaces the records table, so any edits made in the app are lost.

### Configuration

The AI page needs a free key from [console.groq.com](https://console.groq.com). Set it as the `AI_API_KEY` environment variable or put it in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
AI_API_KEY = "your-key-here"
```

To use OpenAI instead, set `AI_PROVIDER = "openai"` in `app_model/ai.py` and use an OpenAI key.

## Usage

1. **Register** a new account (password of at least 8 characters) and **log in**.
2. Open the **Data** page to search and sort the records.
3. Open the **Dashboard** to filter and chart them.
4. Open **Manage** to add, edit or delete records.
5. Open **Ask AI** to ask questions about the data.

## Running the Tests

```bash
python -m pytest
```

## Project Structure

```text
CST1510_CW2/
├── main.py              # Entry point (register, log in, home)
├── pages/
│   ├── 1_Data.py        # Search and sort records
│   ├── 2_Dashboard.py   # Metrics and charts
│   ├── 3_Manage.py      # Add, edit and delete records
│   └── 4_Ask_AI.py      # AI chat assistant
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Users table definition
│   ├── users.py         # Registration and login
│   ├── session.py       # Login state and page protection
│   ├── records.py       # CRUD functions for records
│   ├── ai.py            # Data summary and AI requests
│   └── theme.py         # Shared page styling
├── tests/
│   └── test_project.py  # Automated tests
├── DATA/                # raw.csv and app.db
├── auth.py              # Earlier file-based login (command line)
├── fetch_data.py        # Downloads data from the API
├── load_data.py         # Loads the CSV and old users into SQLite
├── .streamlit/
│   ├── config.toml      # Theme colours
│   └── secrets.toml     # API key (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- Values in SQL are passed as **parameters**, and column names are checked against the table's real columns, to prevent SQL injection.
- The API key is kept out of the code, in an environment variable or `.streamlit/secrets.toml`.
- Protected pages check `st.session_state` and stop logged-out users from seeing the content.
- The AI service receives a summary of the data and a few sample rows, plus the chat history.

## Author

**Shifan Shahir Sharafudeen** · [GitHub](https://github.com/shifan-218)
Built for **CST1510**, Middlesex University Dubai.

## Acknowledgements

- **Data:** [disease.sh](https://disease.sh/) COVID-19 API
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html), [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/), [matplotlib](https://matplotlib.org/), [ipykernel](https://ipython.readthedocs.io/en/stable/install/kernel_install.html), [openai](https://platform.openai.com/docs), [pytest](https://docs.pytest.org/)
