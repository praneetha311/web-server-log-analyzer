# Web Server Log Analyzer

## 📌 Case Study Overview

A startup's web server generates massive log files every day. These files are often several gigabytes in size and may contain corrupted or malformed entries. Traditional file processing approaches fail due to memory issues and program crashes.

This project implements a **Web Server Log Analyzer** using Python that efficiently processes large log files, handles corrupted entries safely, and provides clear analysis results through a **Streamlit web interface**.

---

## 🎯 Problem Statement

The system must:

* Process very large log files (GBs of data)
* Handle corrupted or malformed log entries
* Avoid crashing midway during analysis
* Minimize memory usage

---

## 🛠️ Python Concepts Used

* **File Operations** – Reading log files safely
* **Generators** – Line-by-line processing for large files
* **Exception Handling** – Skipping corrupted log entries
* **Context Managers** – Automatic file handling using `with`
* **Debugging & Logging** – Tracking execution using `debug.log`

---

## 📂 Project Structure

```
web-server-log-analyzer/
│
├── app.py            # Streamlit web application
├── analyzer.py       # Core log analysis logic
├── utils.py          # Generator and parser functions
├── debug.log         # Execution logs (auto-generated)
│
├── logs/
│   └── server.log    # Sample log file
│
└── temp/             # Temporary folder for uploaded files
```

---

## 🚀 How the Application Works

1. User opens the Streamlit web application
2. User uploads a `.log` or `.txt` file
3. File is temporarily stored in the `temp/` folder
4. Log file is read **line by line** using a generator
5. Each log entry is parsed safely using exception handling
6. Statistics and corrupted entries are displayed on the web page
7. Temporary file is deleted after analysis

---

## ▶️ How to Run the Project

### Step 1: Install dependencies

```
pip install streamlit
```

### Step 2: Run the Streamlit app

```
streamlit run app.py
```

### Step 3: Open browser

```
http://localhost:8501
```

Upload a log file and view the analysis instantly.

---

## 📊 Output Details

The application displays:

* Total number of valid requests
* Count of HTTP status codes (200, 404, 500, etc.)
* Number of server errors
* Table of corrupted or malformed log entries

---

## 🐞 Debugging (`debug.log`)

The `debug.log` file records:

* When analysis starts and ends
* Number of processed requests
* Number of corrupted entries

This helps in monitoring execution and debugging issues with large files.

---

## ✅ Key Advantages

* Memory efficient (no full file loading)
* Fault tolerant (handles corrupted logs)
* User-friendly web interface
* Suitable for real-world log analysis

---

## 🎓 Use Cases

* Web server log analysis (Apache, Nginx)
* Application monitoring
* Error tracking and debugging
* Academic mini project / case study

---

## 📌 One-Line Summary

This project demonstrates how Python generators, exception handling, and context managers can be combined with Streamlit to build a scalable and fault-tolerant web server
