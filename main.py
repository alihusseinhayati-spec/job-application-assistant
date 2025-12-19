import json
from browser import start_browser
from analyzer import analyze_form
#from oldautofill import autofill_fields
from autofill import assist_questions



def main():
    with open("data/profile.json", "r") as f:
        profile = json.load(f)

    driver = start_browser()

    url = input("Paste job application URL (or press ENTER if already open): ").strip()
    if url:
        driver.get(url)

    print("\n🟢 Assist Mode Started")
    print("You can freely click, scroll, log in, and move between sections.")
    print("Press ENTER anytime to assist on the current page.")
    print("Type 'q' and press ENTER to quit.\n")

    while True:
        command = input("➡️ Press ENTER to assist | 'q' to quit: ").strip().lower()

        if command == "q":
            print("👋 Exiting assist mode.")
            break

        try:
            fields = analyze_form(driver)
            assist_questions(fields)

            #fields = analyze_form(driver)
            #autofill_fields(driver, fields, profile)
        except Exception as e:
            print("⚠️ Page changed, retrying safely:", e)

    driver.quit()


if __name__ == "__main__":
    main()
