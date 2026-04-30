import requests
import random
import html

# Education-focused category: General Knowledge (ID 9)
EDUCATION_CATEGORY_ID = 9
API_URL = f"https://opentdb.com/api.php?amount=10&category={EDUCATION_CATEGORY_ID}&type=multiple"


def get_education_questions():
    """Fetch 10 multiple-choice General Knowledge questions from Open Trivia DB."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad status codes
        data = response.json()
        if data['response_code'] == 0 and data['results']:
            return data['results']
        else:
            print("API returned no questions or response_code != 0")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Network/API error: {e}")
        return None
    except ValueError:  # includes JSONDecodeError
        print("Failed to parse JSON response")
        return None


def run_quiz():
    questions = get_education_questions()
    if not questions:
        print("Failed to fetch educational questions.")
        return

    score = 0
    print("Welcome to the Education Quiz!\n")

    for i, q in enumerate(questions, 1):
        # Decode HTML entities
        question_text = html.unescape(q['question'])
        correct = html.unescape(q['correct_answer'])
        incorrects = [html.unescape(a) for a in q['incorrect_answers']]

        # Shuffle all options
        options = incorrects + [correct]
        random.shuffle(options)

        # Display question
        print(f"Question {i}: {question_text}")
        for idx, option in enumerate(options, 1):
            print(f"  {idx}. {option}")

        # Get and validate user input
        while True:
            try:
                choice = int(input("\nYour answer (1-4): "))
                if 1 <= choice <= 4:
                    break
            except ValueError:
                pass
            print("Invalid input! Please enter a number between 1 and 4.")

        # Check answer
        if options[choice - 1] == correct:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer: {correct}\n")

    # Final results
    total = len(questions)
    percentage = (score / total) * 100
    print(f"Final Score: {score}/{total}")
    print(f"Percentage: {percentage:.1f}%")


if __name__ == "__main__":
    run_quiz()
