# DevOps Assignment - Python Scripting

This project contains Python scripts for:

- Web scraping quotes from a website
- File operations and data processing

---

# Project Structure

```bash
devops-assignment-py-scripting/
│── webScraper.py
│── file_operations.py
│── requirements.txt
│── README.md
```

---

# Prerequisites

Make sure the following are installed on your system:

- Python 3.x
- pip
- virtualenv (optional but recommended)

Check Python installation:

```bash
python3 --version
```

---

# Create Virtual Environment (venv)

Navigate to the project directory:

```bash
cd ~/Documents/devops-assignment-py-scripting
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

---

# Install Dependencies

Install required Python packages:

```bash
pip install -r requirements.txt
```

---

# Run the Web Scraper Script

Execute:

```bash
python webScraper.py
```

Example Output:

```bash
Website accessed successfully!

Extracted Quotes:

1. “The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.”
2. “It is our choices, Harry, that show what we truly are, far more than our abilities.”
3. “There are only two ways to live your life. One is as though nothing is a miracle. The other is as though everything is a miracle.”
4. “The person, be it gentleman or lady, who has not pleasure in a good novel, must be intolerably stupid.”
5. “Imperfection is beauty, madness is genius and it's better to be absolutely ridiculous than absolutely boring.”
6. “Try not to become a man of success. Rather become a man of value.”
7. “It is better to be hated for what you are than to be loved for what you are not.”
8. “I have not failed. I've just found 10,000 ways that won't work.”
9. “A woman is like a tea bag; you never know how strong it is until it's in hot water.”
10. “A day without sunshine is like, you know, night.”
```

---

# Run the File Operations Script

Execute:

```bash
python file_operations.py
```

Example Output:

```bash
Data written to file successfully.

File Content:
10 20 30 40 50
Python scripting is useful.
Data processing with Python.

Total Lines: 3
Total Words: 13

Data Processing Results:
Numbers: [10, 20, 30, 40, 50]
Sum: 150
Average: 30.0
Maximum: 50
Minimum: 10
```

---

# Deactivate Virtual Environment

When finished, deactivate the virtual environment:

```bash
deactivate
```

---

## Module Not Found Error

Install missing packages:

```bash
pip install <package-name>
```