# CodeAlpha - Website Title Scraper

## Overview

This project was developed as part of the Python Programming Internship at CodeAlpha.

The Website Title Scraper is a Python-based automation script that extracts the title of a webpage and saves it to a text file. The program allows users to enter website URLs, retrieves the webpage content using the Requests library, extracts the title using Regular Expressions, and stores the results for future reference.

The application supports scraping multiple websites in a single session and includes URL validation and exception handling to ensure a smooth user experience.

---

## Features

### Website Title Extraction

* Fetches webpage content from a user-provided URL.
* Extracts the title from the HTML source code.

### URL Validation

* Verifies that URLs begin with `http://` or `https://`.

### Multiple Website Support

* Allows users to scrape multiple websites without restarting the program.

### File Handling

* Saves extracted website titles to a text file.
* Appends new results without overwriting previous data.

### Error Handling

* Handles invalid URLs and connection errors gracefully.

---

## Technologies & Concepts Used

### Technologies Used

* Python 3
* Requests Library
* Regular Expressions (re Module)

### Concepts Demonstrated

* Automation Scripts
* HTTP Requests
* Regular Expressions
* Loops
* Conditional Statements
* Exception Handling
* File Handling
* User Input Processing

---

## Repository Link

https://github.com/deepika-manku/CodeAlpha_WebsiteTitleScraper

---

## How to Run

### 1. Install Required Library

```bash
pip install requests
```

### 2. Clone the Repository

```bash
git clone https://github.com/deepika-manku/CodeAlpha_WebsiteTitleScraper.git
```

### 3. Navigate to the Project Directory

```bash
cd CodeAlpha_WebsiteTitleScraper
```

### 4. Run the Program

```bash
python CodeAlpha_WebsiteTitleScraper.py
```

---

## Sample Interaction

```text
=============================================
      WEBSITE TITLE SCRAPER
=============================================

Enter the website URL: https://www.codealpha.tech

Title extracted successfully!
Website Title: CodeAlpha | Elevate Your Career

Do you want to scrape another website? (yes/no): yes

Enter the website URL: https://www.python.org

Title extracted successfully!
Website Title: Welcome to Python.org

Do you want to scrape another website? (yes/no): no

Thank you for using Website Title Scraper!
```

---

## Output File

The extracted titles are stored in:

```text
website_title.txt
```

Example:

```text
Website URL: https://www.codealpha.tech
Website Title: CodeAlpha | Elevate Your Career
--------------------------------------------------
Website URL: https://www.python.org
Website Title: Welcome to Python.org
--------------------------------------------------
```

---

## Learning Outcomes

Through this project, I gained practical experience in:

* Sending HTTP requests using the Requests library.
* Extracting information from HTML using Regular Expressions.
* Building automation scripts in Python.
* Handling user inputs and validation.
* Implementing exception handling.
* Working with file operations for data storage.
* Developing and documenting projects using GitHub.

---

## Author

**Manku Deepika**

Python Programming Intern at CodeAlpha
