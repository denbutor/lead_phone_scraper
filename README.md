## LeadPhone Scraper

A program for automatically finding unique phone numbers of companies based on a list of leads.

### How to run:
1. Install dependencies: `pip install -r requirements.txt`
2. Place the input file `phones.csv` in the `data/input/` folder.
3. Run the script: `python src/main.py`
4. The result will be in the `data/output/` folder.

### Features:
- Checking the country code.
- Cleaning numbers from characters.
- Uniqueness control (1 phone = 1 lead).