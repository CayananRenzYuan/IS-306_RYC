# Week 13 - Cloud Application Development

## Overview
This folder contains the Week 13 Flask Cloud API exercises.

## Requirements
- Python
- Flask
- Pytest

## Project Files
- app.py - Flask REST API
- greeting.py - Greeting function with input validation
- test_greeting.py - Unit tests
- .gitignore - Files excluded from Git tracking

## Setup
Create a virtual environment using `python -m venv .venv`.

Activate it using `.\.venv\Scripts\Activate.ps1`.

Install Flask and Pytest using `python -m pip install flask pytest`.

## Run the Flask API
Execute `python app.py`.

Open http://127.0.0.1:5000 in your browser.

## Run Unit Tests
Execute `python -m pytest -q`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Homepage |
| POST | /api/greet | Greeting API |
| GET | /api/students | Read students |
| POST | /api/students | Create student |

## Notes
Student records are stored in memory and reset when the Flask server restarts.
