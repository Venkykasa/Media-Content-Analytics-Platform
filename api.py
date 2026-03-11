from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Prabhas@123",
    database="media_analytics"
)

@app.route("/data")
def get_all_data():
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM yearly_metrics")
    result = cursor.fetchall()
    return jsonify(result)

@app.route("/data/<int:year>")
def get_year_data(year):
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM yearly_metrics WHERE year=%s", (year,))
    result = cursor.fetchone()
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)