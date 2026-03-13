from serp_fetcher import get_ai_overview_urls
from scraper import scrape_page
from analyzer import analyze_structure
from llm_analysis import run_gap_analysis
from report_generator import generate_report


def main():

    keyword = input("Enter keyword: ")
    client_url = input("Enter client URL: ")

    print("Fetching AI Overview sources...")
    urls = get_ai_overview_urls(keyword)

    competitors = []

    for url in urls:
        print("Scraping:", url)
        page = scrape_page(url)
        analysis = analyze_structure(page)
        competitors.append(analysis)

    print("Scraping client article...")
    client_page = scrape_page(client_url)
    client_analysis = analyze_structure(client_page)

    print("Running LLM analysis...")
    gap_analysis = run_gap_analysis(competitors, client_analysis)

    generate_report(keyword, urls, competitors, client_analysis, gap_analysis)


if __name__ == "__main__":
    main()