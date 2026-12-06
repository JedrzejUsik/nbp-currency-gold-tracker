import transform
import json
import requests
import extract

def main():

    while True:
        try:
            trial_currency = input("Provide the currency code: ")
            trial_last_days = int(input("Provicde a number of last recorded days: "))
            currency_data = extract.fetch_currency_rates(trial_currency, trial_last_days)
            break
        except requests.exceptions.HTTPError as error:
            print(f"HTTP error: {error}")
        except requests.exceptions.Timeout as error:
            print(f"Timeout error: {error}")
        except requests.exceptions.ConnectionError as error:
            print(f"Connection error: {error}")
        except requests.exceptions.JSONDecodeError as error:
            print(f"JSON decode error: {error}")
        except (TypeError, ValueError) as error:
            print(f"Invalid input, {error}. Please try again.")

    # PRINT RESULTS

    print(f"Currency code: {currency_data["code"]}")
    print(f"Number of fetched records: {len(currency_data["rates"])}")
    print(f"Mean rate in denoted last days: {transform.calculate_mean(currency_data["rates"]):.4f}")
    print(f"Min rate in denoted last days: {transform.calculate_min(currency_data["rates"]):.4f}")
    print(f"Max rate in denoted last days: {transform.calculate_max(currency_data["rates"]):.4f}")

    with open("data/nbp_rates.json", "w", encoding="utf-8") as file:
        json.dump(currency_data, file, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    main()