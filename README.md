# Smart Expense Tracker API

This project is a REST API built with **FastAPI** for managing personal expenses. It allows users to add, view, filter, calculate, and delete expenses while storing the data in a local JSON file.

## Features

* Add a new expense
* View all expenses
* Filter expenses by category
* Calculate total expenses (overall and by category)
* Delete an expense
* Monthly summary endpoint (Bonus)
* Interactive API documentation using Swagger (`/docs`)

## Project Structure

```text
smart-expense-tracker/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── src/
│   ├── main.py
│   ├── expenses.json
│   └── __init__.py
└── tests/
    ├── test_expenses.py
    └── __init__.py
```

## Getting Started

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment (Windows)

```bash
venv\Scripts\activate
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
uvicorn src.main:app --reload
```

Once the server is running, open the following URL in your browser to access the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Running the Tests

Run the following command to execute the test suite:

```bash
pytest
```

## Technologies Used

* Python 3.11
* FastAPI
* Uvicorn
* Pytest
* JSON (for data storage)

