import json
from navigator import navigation_prompt


def load_memory():
    with open("data/answers.json", "r") as f:
        return json.load(f)


def save_memory(data):
    with open("data/answers.json", "w") as f:
        json.dump(data, f, indent=2)


def assist_questions(fields):
    memory = load_memory()
    memory.setdefault("questions", {})

    index = 0

    while 0 <= index < len(fields):
        field = fields[index]

        qid = field["fingerprint"]
        label = field.get("label")
        placeholder = field.get("placeholder")
        name = field.get("name")

        text = label or placeholder or name or "Unlabeled question"

        print(f"\nQuestion {index + 1}/{len(fields)}")
        print(f"📝 {text}")

        # If already answered
        if qid in memory["questions"]:
            known = memory["questions"][qid]["answer"]
            print(f"🧠 Known answer: {known}")

            choice = input("[u] use  [e] edit  [p] previous  [n] next: ").strip().lower()

            if choice == "u":
                field["element"].clear()
                field["element"].send_keys(known)
                index += 1
                continue

            if choice == "e":
              answer = input("New answer (will overwrite saved answer): ").strip()

              # Clear field safely
              try:
                  field["element"].clear()
                  field["element"].send_keys(answer)
              except:
                 print("⚠️ Element stale, but answer will be saved.")

            # FORCE overwrite memory
            memory["questions"][qid] = {
            "text": text,
            "answer": answer
            }

            index += 1
            continue
            if choice == "p":
                index -= 1
                continue
            else:
                index += 1
                continue

        else:
            choice = navigation_prompt()

            if choice == "s":
                index += 1
                continue
            if choice == "p":
                index -= 1
                continue
            if choice == "q":
                break
            if choice != "a":
                index += 1
                continue

            answer = input("Your answer: ").strip()

        # Save answer
        memory["questions"][qid] = {
            "text": text,
            "answer": answer
        }

        try:
            field["element"].clear()
            field["element"].send_keys(answer)
        except Exception as e:
            print("⚠️ Element became stale, answer saved for future use.")

        index += 1

    save_memory(memory)
