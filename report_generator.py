import json


def generate_report(keyword, urls, competitors, client_data, gap_analysis):

    report = {
        "keyword": keyword,
        "ai_overview_urls": urls,
        "competitor_analysis": competitors,
        "client_analysis": client_data,
        "gap_analysis": gap_analysis
    }

    with open("report.json", "w") as f:
        json.dump(report, f, indent=2)

    print("Report saved as report.json")