"""Ankur Sharma: suspect directory, interview questions, and interview history."""

class InterviewManager:
    QUESTIONS = [
        "Where were you at the time of the incident?",
        "Did you have any disagreement or motive?",
        "Did you notice anything unusual?"
    ]

    def __init__(self):
        self.interview_history = []

    def get_suspect_statement(self, case, suspect_name):
        for suspect in case["suspects"]:
            if suspect["name"] == suspect_name:
                return suspect["statement"]
        return "Suspect not found."

    def ask_question(self, case, suspect_name, question_number):
        if suspect_name not in [s["name"] for s in case["suspects"]]:
            return "This suspect is not part of the selected case."
        if question_number not in (1, 2, 3):
            return "Choose a question number from 1 to 3."
        answers = case["answers"].get(suspect_name, [])
        if len(answers) < question_number:
            return "No answer is available for this question."
        answer = answers[question_number - 1]
        record = (suspect_name, question_number, answer)
        if record not in self.interview_history:
            self.interview_history.append(record)
        return answer

    def get_history(self):
        return list(self.interview_history)

    def reset(self):
        self.interview_history.clear()
