# Cat Fact Machine

A simple CLI tool that fetches random cat facts from a public API and lets you keep requesting more on demand.

## What it does

- Fetches a random cat fact from the catfact.ninja API
- Prints the fact to the console
- Asks the user if they want another fact (y/n)
- Keeps fetching new facts as long as the user says "y"
- Exits gracefully when the user says "n", or if the API request fails

## Tech Used

- Python
- `requests` library for HTTP calls
- [catfact.ninja](https://catfact.ninja/) public API

## How to Run

1. Clone this repository
2. Install dependencies:
3. pip install -r requirements.txt 
4. Run the script:
5. python main.py
6. Type `y` to get another fact, or `n` to quit
