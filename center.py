import pandas as pd
from scrapper import get_quotes
from qoute_processor import process_quotes, get_data

# Scrape quotes from the first 5 pages
for page_number in range(1, 6):

    quote_list, author_list = get_quotes(page_number)

    if quote_list is None:
        break

    process_quotes(quote_list, author_list)

# Get all collected data
all_quotes = get_data()

# Create a DataFrame
quotes_dataframe = pd.DataFrame(
    all_quotes,
    columns=["Quote + Author"]
)

# Save data to a CSV file
quotes_dataframe.to_csv("scrapped_quotes.csv", index=False)

print("Scraping completed successfully!")
print("Total quotes collected:", len(all_quotes))