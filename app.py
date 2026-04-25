from flask import Flask, render_template, request,session
import mysql.connector

app=Flask(__name__)

conn = mysql.connector.connect(
    host = "127.0.0.1",
    user = "root",
    password = "lehlohonolo",
    database = "hloni",
    
)
cursor = conn.cursor(dictionary=True)

cursor.execute("CREATE DATABASE IF NOT EXISTS hloni")
cursor.execute("USE hloni")

cursor.execute(""" CREATE TABLE IF NOT EXISTS hloni (
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    student_number VARCHAR(20),
    email_address VARCHAR(255) UNIQUE
)""")

@app.route('/')
def home():
    return render_template("index.html")



if __name__ == "__main__":
    app.run(debug=True)