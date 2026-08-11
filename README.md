# Project TePa (Teacher Panel)

A Python-based Web Scraper designed to extract public information about teachers from Baku public school portals (`bakimektebleri.edu.az`). 

This tool collects educator profiles—including names, taught subjects, roles, and educational backgrounds. And compiles them into a structured JSON dataset for use in directory platforms, research, or contact panels.

## Features

* **Comprehensive Data Extraction:** Scrapes teacher names, assigned subjects, job titles, and educational institutions.
* **Polite Scraping Architecture:** Features randomized request delays (1.5 to 3.0 seconds) and session pooling to minimize server load.
* **Interruption Handling:** Safely catches manual exits (`Ctrl + C`) and saves all collected records up to that point to prevent data loss.
* **Real-time CLI Progress:** Console display showing school processing status, current teacher count, and running totals.

## Data Output

Extracted records are exported directly to `database.json` in the following format:

```json
[
  {
    "school_id": 1,
    "name": "Nigar Məmmədova",
    "subject": "Riyaziyyat",
    "job": "Müəllim",
    "education": "Azərbaycan Dövlət Pedaqoji Universiteti"
  }
]

```

## Requirements

* Python 3.8 or higher
* `requests`
* `beautifulsoup4`

## Installation

1. **Clone the repository:**
```bash
git clone [(https://github.com/BroadSpectrumAntiBiotics/Project-TePa).git]
cd project-tepa

```


2. **Install dependencies:**
```bash
pip install requests beautifulsoup4

```



## Usage

Run the script directly from your terminal:

```bash
python app.py

```

* **Target Range:** By default, the script iterates through school IDs `1` to `350` and page indexes `1` to `19`.
* **Stopping Early:** Press `Ctrl + C` at any time to halt execution. The script will flush current memory and write all scraped records into `database.json`.

## Configuration Options

To adjust scraping limits or target specific school IDs, modify the ranges inside `main.py`:

```python
# Adjust school ID range (e.g., schools 1 through 50)
for school in range(1, 51):
    
    # Adjust maximum page depth per school
    for n in range(1, 10):

```

## Disclaimer

This project is intended for educational and analytical purposes. Ensure compliance with the terms of service of the target website and maintain respectful request rates when querying public endpoints.

```

```
