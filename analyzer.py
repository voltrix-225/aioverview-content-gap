def analyze_structure(page_data):

    soup = page_data["soup"]
    text = page_data["text"]

    h1 = len(soup.find_all("h1"))
    h2 = len(soup.find_all("h2"))
    h3 = len(soup.find_all("h3"))

    lists_present = len(soup.find_all(["ul", "ol"])) > 0
    tables_present = len(soup.find_all("table")) > 0

    faq_present = False
    for tag in soup.find_all(["h2", "h3"]):
        if "faq" in tag.get_text().lower():
            faq_present = True

    word_count = len(text.split())

    return {
        "url": page_data["url"],
        "word_count": word_count,
        "h1_count": h1,
        "h2_count": h2,
        "h3_count": h3,
        "lists_present": lists_present,
        "tables_present": tables_present,
        "faq_present": faq_present
    }