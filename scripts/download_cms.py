import requests
import json
url = "https://data.cms.gov/data.json"
title = "Opt Out Affidavits"


def download_cms():
    response = requests.get(url).json()
    dataset = response['dataset']
    for set in dataset:
        if title == set['title']:
            for distro in set['distribution']:
                if 'format' in distro.keys() and 'description' in distro.keys():
                    if distro['format'] == "API" and distro['description'] == "latest":
                        latest_distro = distro['accessURL']
    stats_endpoint = latest_distro + "/stats"
    stats_response = requests.get(stats_endpoint).json()
    total_rows = stats_response['total_rows']

    i = 0
    size = 5000
    all_rows = []
    while i < total_rows:
        offset_url = f"{latest_distro}?size={size}&offset={i}"
        offset = i
        offset_response = requests.get(offset_url).json()
        all_rows.extend(offset_response)
        i = i+size

    result_json = json.dumps(all_rows, indent=2)
    return result_json
