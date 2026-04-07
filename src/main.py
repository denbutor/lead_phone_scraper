import os
from parser import load_leads, save_results
from search_engine import get_potential_sources
from scraper import fetch_page_content, extract_phones
from validator import is_phone_matching_country
from utils import extract_domain_from_email, clean_phone_number


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_path = os.path.join(base_dir, 'data', 'input', 'phones.csv')
    output_path = os.path.join(base_dir, 'data', 'output', 'processed_leads.csv')

    df = load_leads(input_path)
    if df is None: return

    used_phones = set()

    for index, row in df.iterrows():
        email = str(row.get('email', ''))
        location = str(row.get('location', ''))
        domain = extract_domain_from_email(email)

        if not domain:
            df.at[index, 'status'] = "Немає домену"
            continue

        urls = get_potential_sources(domain)
        found = False

        for url in urls:
            content = fetch_page_content(url)
            potential_phones = extract_phones(content)

            for p in potential_phones:
                cleaned = clean_phone_number(p)
                if len(cleaned) > 8 and is_phone_matching_country(cleaned, location):
                    if cleaned not in used_phones:
                        df.at[index, 'phone'] = cleaned
                        df.at[index, 'phone_source'] = url
                        df.at[index, 'status'] = "Знайдено"
                        used_phones.add(cleaned)
                        found = True
                        break
            if found: break

        if not found:
            df.at[index, 'status'] = "немає унікального телефону"

        print(f"Оброблено {index + 1}/{len(df)}: {email}")

    save_results(df, output_path)
    print("Готово!")


if __name__ == "__main__":
    main()