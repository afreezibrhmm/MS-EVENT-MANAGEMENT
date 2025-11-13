from flask import Flask, render_template, request
import csv
from datetime import datetime
import os

app = Flask(__name__)

# File to store bookings
FILENAME = "event_bookings.csv"

# Create file with header if not exists
if not os.path.exists(FILENAME):
    with open(FILENAME, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Name", "Category", "Event Date", "Event Time"])

@app.route('/')
def index():
    categories = [
        "Photography and Videography",
        "Event Decors",
        "Desserts and Cakes",
        "Mehandi",
        "Muttupattu"
    ]
    return render_template('index.html', categories=categories)

@app.route('/book', methods=['POST'])
def book_event():
    name = request.form['name']
    category = request.form['category']
    event_date = request.form['event_date']
    event_time = request.form['event_time']
    timestamp = datetime.now().strftime("%d-%m-%y %H:%M:%S")

    # Save to CSV
    with open(FILENAME, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, name, category, event_date, event_time])

    message = f"✅ Booking confirmed for {name} — {category} on {event_date} at {event_time}!"
    
    categories = [
        "Photography and Videography",
        "Event Decors",
        "Desserts and Cakes",
        "Mehandi",
        "Muttupattu"
    ]
    
    return render_template('index.html', message=message, categories=categories)

if __name__ == '__main__':
    app.run(debug=True)
