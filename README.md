# Team Availability Tracker

## Project Description
Team Availability Tracker is a web-based application that helps teams monitor and manage the availability of their members in real time.

## Features
- View all team members.
- Update availability status.
- Three statuses: Available, Busy, and Away.
- Dashboard with availability statistics.
- Automatic dashboard refresh every 10 seconds.
- SQLite database for storing team information.
- Flask REST API for status updates.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure
```text
Team-Availability-Tracker/
│
├── app.py
├── requirements.txt
├── README.md
└── team.db
```

## Installation

1. Clone this repository:
   git clone YOUR_GITHUB_REPOSITORY_URL

2. Install dependencies:
   pip install -r requirements.txt

3. Run the application:
   python app.py

4. Open your browser:
   http://127.0.0.1:5000

## How It Works
The application displays team members and their current availability. Users can change a member's status using a dropdown menu. Changes are saved in the SQLite database and reflected in the dashboard.

## Database
SQLite stores:
- Member ID
- Member name
- Availability status
- Last updated timestamp

## Author
Spoorthi Poojary
