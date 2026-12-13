"""AI-Driven Resume Personality Analyzer (terminal app)."""
from data import JOB_ROLES
from features import extract_features
from model import predict_traits, train_models

MIN_WORDS = 30


def read_resume():
    """Returns resume text, or None if the user wants to quit."""
    while True:
        choice = input("\n1) Load .txt file  2) Paste text  3) Quit\nChoose: ").strip()
        if choice == "3":
            return None
        if choice == "1":
            path = input("File name or path: ").strip().strip('"')
            if not path.lower().endswith(".txt"):
                print("Only .txt files are supported.")
                continue
            try:
                with open(path, encoding="utf-8") as file:
                    text = file.read()
            except (OSError, UnicodeDecodeError):
                print("Could not read that file. Check the name and save it as UTF-8.")
                continue
        elif choice == "2":
            print("Paste the resume, then type END on a new line:")
            lines = []
            while (line := input()).strip().upper() != "END":
                lines.append(line)
            text = "\n".join(lines)
        else:
            print("Invalid choice. Enter 1, 2 or 3.")
            continue

        if len(text.split()) < MIN_WORDS:
            print(f"Too short. Please give at least {MIN_WORDS} words.")
            continue
        return text


def choose_role():
    roles = list(JOB_ROLES)
    for number, role in enumerate(roles, 1):
        print(f"{number}) {role}")
    while True:
        choice = input("Choose job role: ").strip()
        if choice in [str(n) for n in range(1, len(roles) + 1)]:
            return roles[int(choice) - 1]
        print("Invalid choice. Enter a number from the list.")


def show_report(features, scores, role):
    print("\n===== LINGUISTIC FEATURES =====")
    print("Words:", features["word_count"])
    print("Top words:", ", ".join(f"{w} ({c})" for w, c in features["top_words"]))
    print("Action verbs:", sum(features["action_verbs"].values()))
    print("Achievement lines:", features["achievements"])
    print("Years of experience (estimate):", features["experience_years"])

    print("\n===== BIG FIVE ESTIMATE =====")
    for trait, score in scores.items():
        if score is None:
            print(f"{trait:<20} not enough evidence")
        else:
            print(f"{trait:<20} {'#' * (score // 5):<20} {score}/100")

    print(f"\n===== INSIGHTS FOR: {role} =====")
    gaps = []
    for (trait, score), target in zip(scores.items(), JOB_ROLES[role]):
        if score is None:
            print(f"- Ask about {trait}: the resume gives no clear signal.")
            continue
        gaps.append(abs(score - target))
        if score >= target:
            print(f"- {trait}: meets the role profile.")
        else:
            print(f"- {trait}: below the profile, explore it in the interview.")
    if gaps:
        print(f"Role match: {round(100 - sum(gaps) / len(gaps))}% "
              f"(based on {len(gaps)} of 5 traits)")
    print("Note: a demo estimate only. Do not use it alone to hire or reject.")


def main():
    print("=== Resume Personality Analyzer ===")
    models = train_models()
    while (text := read_resume()) is not None:
        role = choose_role()
        show_report(extract_features(text), predict_traits(text, models), role)
    print("Goodbye!")


if __name__ == "__main__":
    main()