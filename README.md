# FastAPI Task API

A simple REST API built with FastAPI and SQLite that allows users to create, read, update, and delete tasks.

## Features

- FastAPI backend
- SQLite database persistence
- SQLAlchemy ORM
- Full CRUD operations

## Endpoints

GET /tasks  
GET /tasks/{id}  
POST /tasks  
PATCH /tasks/{id}  
DELETE /tasks/{id}

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite

## Run Locally

```bash
pip install -r requirements.txt
python -m uvicorn main:app --reload