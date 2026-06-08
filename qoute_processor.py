stored_quotes = []
unique_quotes = set()

def process_quotes(quote_list, author_list):
    global stored_quotes, unique_quotes

    for quote, author in zip(quote_list, author_list):

        quote_text = quote.text.strip() if quote else "No Quote Found"
        author_name = author.text.strip() if author else "Unknown Author"

        full_quote = f"{quote_text} — {author_name}"

        if full_quote not in unique_quotes:
            unique_quotes.add(full_quote)
            stored_quotes.append(full_quote)

def get_data():
    return stored_quotes