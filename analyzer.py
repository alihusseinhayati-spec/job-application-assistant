from selenium.webdriver.common.by import By
import hashlib


def normalize_text(text):
    return " ".join(text.lower().split())


def question_fingerprint(label, placeholder, name):
    base = label or placeholder or name or "unknown"
    base = normalize_text(base)
    return hashlib.sha256(base.encode()).hexdigest()


def get_label_text(driver, element):
    label_text = ""

    field_id = element.get_attribute("id")
    if field_id:
        labels = driver.find_elements(By.XPATH, f"//label[@for='{field_id}']")
        if labels:
            label_text = labels[0].text

    if not label_text:
        try:
            parent_label = element.find_element(By.XPATH, "ancestor::label")
            label_text = parent_label.text
        except:
            pass

    return label_text.strip()


def analyze_form(driver):
    fields = []

    elements = (
        driver.find_elements(By.TAG_NAME, "input") +
        driver.find_elements(By.TAG_NAME, "textarea") +
        driver.find_elements(By.TAG_NAME, "select")
    )

    for el in elements:
        field_type = el.get_attribute("type") or el.tag_name
        name = el.get_attribute("name")
        placeholder = el.get_attribute("placeholder")
        required = el.get_attribute("required") is not None
        label = get_label_text(driver, el)

        fingerprint = question_fingerprint(
            label=label,
            placeholder=placeholder,
            name=name
        )

        fields.append({
            "fingerprint": fingerprint,
            "element": el,
            "tag": el.tag_name,
            "type": field_type,
            "name": name,
            "placeholder": placeholder,
            "label": label,
            "required": required
        })

    return fields
