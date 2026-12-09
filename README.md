# Business Manager

A simple management system for small auto repair shops. It keeps a record of customers, their vehicles, and the services performed, along with the cost and payments for each service.

## Features

- Customer registration with duplicate detection by phone
- Vehicle registration
- Service history
- Payments (partial payments supported)
- Income and pending balance reports
- English / Spanish interface

## Screenshots
![Dashboard](screenshots/dashboard.png)
![Customers](screenshots/customers.png)

## Tech Stack

- Python
- SQLite
- Pandas
- Streamlit

## Installation

```
git clone https://github.com/yefer30-maker/Business_Manager.git
cd Business_Manager
pip install -r requirements.txt
python database.py
streamlit run app.py
```

## Roadmap

- Parts inventory
- Maintenance reminders

