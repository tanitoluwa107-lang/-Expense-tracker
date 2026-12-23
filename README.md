💰 Expense Tracker
MTHA Project 1000 Capstone Project 2026
Author: Adesanya Demilade Emmanuella
Student ID: KSF 1112

A simple full-stack app to track where your money goes — add expenses, filter by category, see totals, and view spending in a chart.

Live Demo: https://expense-tracker-frontend-x1y2.onrender.com

Live API: https://expense-tracker-19et.onrender.com/

Features

Add expense (amount, category, date, note)

View all expenses in a list

Filter by category

See total spent + total per category

Doughnut chart of spending by category

Delete an expense

Tech Stack

Frontend: HTML, CSS, JavaScript, Chart.js

Backend: Python, Flask, Flask-CORS

Hosting: Render (frontend as Static Site, backend as Web Service)

Version Control: Git + GitHub

Project Structure

backend / app.pybackend / requirements.txt

backend / expenses.jsonfrontend / index.htmlREADME.md

Run Locally
Backend: go into backend folder, run pip install -r requirements.txt, then python app.py. It runs at http://127.0.0.1:5000

Frontend: open frontend / index.html in your browser.

For local testing, change the API URL in frontend / index.html to http://127.0.0.1:5000 

API Endpoints 

GET / — Check API is runningGET /expenses — Get all expenses

GET /expenses?category=Food — Filter by category

POST /expenses — Add an expense

DELETE /expenses/<id> — Delete an expense

GET /summary — Total + total per category