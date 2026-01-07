# Customers Management Service

Full-stack web application for managing customers with Flask (backend) and React (frontend).

## Features

- View all customers in a responsive table
- RESTful API endpoints
- MongoDB Atlas integration
- React frontend with Bootstrap styling

## Tech Stack

- **Backend:** Flask, Python
- **Frontend:** React (CDN), Bootstrap
- **Database:** MongoDB Atlas

## API Endpoints

- `GET /customers` - Get all customers
- `GET /customers/<id>` - Get a customer by ID

## Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the server:
```bash
python app.py
```

3. Open in browser:
```
http://localhost:5002
```

## Deployment

This app is configured to deploy on Render.

## Project Structure

```
service_customers/
├── config/          # Database configuration
├── models/          # Data models
├── controllers/     # Business logic
├── routes/          # API routes
├── static/          # Frontend assets (CSS, JS)
├── templates/       # HTML templates
└── app.py           # Main application
```
