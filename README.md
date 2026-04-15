# Shop Stock API

## Overview
A simple Flask-based Inventory Management System for managing shop products. It supports CRUD operations and external product lookup using OpenFoodFacts API.

## Features
- Add products
- View all products
- Update products
- Delete products
- Scan product barcode using external API
- CLI interface for interaction

## Tech Stack
- Python
- Flask
- Flask-SQLAlchemy
- Requests

## Project Structure
app.py - Main Flask API and routes  
models.py - Database model  
external.py - External API integration  
cli.py - Command line interface  
run.py - Starts the server  

## Setup

```bash
pip install flask flask_sqlalchemy requests
python run.py
```

## API Endpoints

### Get all products
GET /products

### Create product
POST /products

### Update product
PATCH /products/<id>

### Delete product
DELETE /products/<id>

### Scan product
GET /scan/<barcode>

## Run CLI
```bash
python cli.py
```

## Notes
Make sure the Flask server is running before using the CLI.

## Author
Inventory System Project (Flask Lab)
