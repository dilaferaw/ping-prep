import json
import os

import requests

from models import MCQ


def load_local_questions(folder_path):
    """
    Reads JSON files from a directory and converts them to MCQ objects.
    Includes Error Handling to prevent server crashes.
    """

    questions = []

    # Construct the full file path
    file_path = os.path.join(folder_path, "questions.json")

    # ERROR HANDLING: Try to open the file
    try:
        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                data = json.load(f)

                # Convert dictionary objects to MCQ objects
                for item in data:
                    obj = MCQ(**item)
                    questions.append(obj)

    except json.JSONDecodeError:
        print(f"Error: {file_path} contains invalid JSON.")
    except Exception as e:
        print(f"Unexpected error reading file: {e}")

    return questions


def fetch_remote_questions(api_url):
    """
    Fetches data from an external API and maps it to MCQ objects.
    Includes Timeout and Error Handling.
    """

    questions = []

    try:
        # Fetch data with a 5 seconds Timeout
        response = requests.get(api_url, timeout=5)

        # Raise an error if the server sent a 404 or 500 code
        response.raise_for_status()

        data = response.json()

        # SIMULATION: The API returns "posts", we'll pretend they are questions
        # to practice data mappimg
        for item in data[:2]:  # Just taking the first two for demo
            # We map the foreign API schema to OUR MCQ schema
            new_q = MCQ(
                id=item["id"],
                question_text=item["title"],
                options=["Option A", "Option B", "Option C", "Option D"],
                correct_answer_id=0,
            )
            questions.append(new_q)

    except requests.exceptions.Timeout:
        print("Error: The API request Timed out.")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching API: {e}")

    return questions
