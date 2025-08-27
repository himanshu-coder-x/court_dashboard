import requests
from bs4 import BeautifulSoup

def scrape_court_data(case_type, case_number, court_name, year):
# Build the URL based on provided parameters
    url = f"https://example.com/search?type={case_type}&number={case_number}&court={court_name}&year={year}"
    return fetch_case_data(url)

def fetch_case_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise error for HTTP errors
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')

    cases = []
    for case_row in soup.select(".case-row"):  # Adjust CSS selector as needed
        case_number = case_row.select_one(".case-number").get_text(strip=True) if case_row.select_one(".case-number") else "N/A"
        case_title = case_row.select_one(".case-title").get_text(strip=True) if case_row.select_one(".case-title") else "N/A"
        hearing_date = case_row.select_one(".hearing-date").get_text(strip=True) if case_row.select_one(".hearing-date") else "N/A"

        cases.append({
            "case_number": case_number,
            "case_title": case_title,
            "hearing_date": hearing_date
        })

    return cases

# Example usage:
if __name__ == "__main__":
    results = scrape_court_data("civil", "12345", "DelhiHighCourt", "2025")
    for case in results:
        print(case)
