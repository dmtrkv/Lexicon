# Lexicon

Lexicon is a collection of Python learning labs and small projects. The exercises cover Python fundamentals, databases, data analysis, machine learning, and web APIs. Most files are independent examples or exercises; run them individually from the repository root.

## Repository structure

- `Labs/Python/` — nine labs covering basics, collections, control flow, functions, scope, comprehensions, classes, and object-oriented programming.
- `Labs/SQL/` — SQL practice, including webshop and cinema examples.
- `Labs/NoSQL/` — MongoDB connection, query, and webshop seed exercises.
- `Labs/API/` — HTTP client exercises, API integrations, and a FastAPI movie API.
- `Labs/Data/` — Jupyter notebooks, CSV datasets, and image assets for data analysis labs.
- `Labs/ML/` — machine-learning exercises using apartment-price and customer-churn data, with pandas and scikit-learn.
- `Labs/LLM/` — Ollama exercises on language models, prompt design, structured customer-support tickets, and reply generation using Brightline Bikes sample data.
- `Checkpoints/` — checkpoint-style Python practice.
- `Projects/Bookable/` — an interactive in-memory booking system demo.
- `Projects/Flights/` — a flight-delay data analysis project with a notebook, flight and airport datasets, and a report.
- `Projects/ML/` — a taxi-fare prediction project with a notebook and taxi-trip dataset.

## Data labs

The `Labs/Data/` folder contains Jupyter notebooks (`lab1.ipynb`–`lab8.ipynb`) and the datasets and image files they use. The CSV files include bike rental, library member and loan, webshop order, customer, and accommodation listing data; both original and cleaned versions are provided for some datasets.

## Machine-learning labs

The `Labs/ML/` exercises introduce learning excercises with pandas and scikit-learn. Run the scripts from the repository root with `python Labs/ML/lab1.py` or `python Labs/ML/lab2.py`. They require pandas, scikit-learn, and (for the first lab) matplotlib.

## Flights project

`Projects/Flights/` explores flight delays using `flights.csv` and airport metadata from `airports.csv`. Its notebook and report examine delay patterns by airport, time, and weekday, and consider the relationship between flight distance and delay. The folder also includes cleaned and merged datasets and supporting charts.

## Machine-learning project

`Projects/ML/` contains `predict.ipynb` and its `taxi_trips.csv` dataset. The notebook explores New York taxi fares, cleans and charts the data, then prepares features and compares linear regression, a decision tree, and K-nearest neighbors regressors. Run the notebook from `Projects/ML/` so its relative dataset path resolves. The notebook uses pandas, matplotlib, and scikit-learn.

## Requirements

Use Python 3.10 or later for the API examples (they use modern type hints). The booking demo supports Python 3.8 or later. Some labs need third-party packages or local services:

- HTTP labs: `requests`
- GitHub token and FastAPI labs: `python-dotenv`
- FastAPI server: `fastapi` and `uvicorn`
- Machine-learning labs: `pandas`, `scikit-learn`, and `matplotlib` (for `Labs/ML/lab1.py`)
- LLM labs: the Ollama Python package, a running local Ollama service, and the `llama3.2` model; `pydantic` is also used in `lab3.py`.
- MongoDB labs: `pymongo` and a MongoDB server at `mongodb://localhost:27017/`
- SQL labs use SQLite and SQL scripts; a database browser or the `sqlite3` command-line tool may be useful.

Install only the dependencies needed for the lab you plan to run. For example:

```bash
python -m pip install requests python-dotenv
```

## Running examples

Run a standalone Python lab from the repository root:

```bash
python Labs/Python/Lab1/lab1.py
```

## Notes

- Database and network exercises may need a local database service or an internet connection.
- The MongoDB seed script drops and recreates the `customers`, `products`, and `orders` collections in its `webshop` database. Use it only when you intend to reset that sample data.
- Some exercise files contain unfinished prompts or commented-out solutions; they are intended for practice rather than as a complete application.
