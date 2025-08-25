import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.olx.in/items/q-car-cover"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

response = requests.get(url, headers=headers)

if response.status_code != 200:
    print(f"Failed to retrieve page: {response.status_code}")
    exit()

soup = BeautifulSoup(response.text, 'html.parser')

listings = soup.find_all('li', attrs={'data-aut-id': 'itemBox'})

results = []

for item in listings:
    try:
        title_elem = item.find('span', attrs={'data-aut-id': 'itemTitle'})
        title = title_elem.text.strip() if title_elem else 'N/A'
        
        price_elem = item.find('span', attrs={'data-aut-id': 'itemPrice'})
        price = price_elem.text.strip() if price_elem else 'N/A'
        
        details_elem = item.find('span', attrs={'data-aut-id': 'itemDetails'})
        details = details_elem.text.strip() if details_elem else 'N/A'
        
        location_elem = item.find('span', attrs={'data-aut-id': 'item-location'})
        location = location_elem.text.strip() if location_elem else 'N/A'
        
        link_elem = item.find('a')
        link = 'https://www.olx.in' + link_elem['href'] if link_elem else 'N/A'
        
        img_elem = item.find('img')
        image = img_elem['src'] if img_elem and 'src' in img_elem.attrs else 'N/A'
        
        results.append({
            'Title': title,
            'Price': price,
            'Details': details,
            'Location': location,
            'Link': link,
            'Image': image
        })
    except Exception as e:
        print(f"Error parsing item: {e}")


if results:
    with open('olx_car_cover_results.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['Title', 'Price', 'Details', 'Location', 'Link', 'Image'])
        writer.writeheader()
        writer.writerows(results)
    print(f"Results saved to olx_car_cover_results.csv with {len(results)} entries.")
else:
    print("No results found.")