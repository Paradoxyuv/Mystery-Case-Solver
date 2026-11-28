"""Aryan Sinha: game rules, accusation validation, and score calculation."""

class GameRules:
    MINIMUM_CLUES = 3
    CLUE_POINTS = 10
    INTERVIEW_POINTS = 5
    CORRECT_ACCUSATION_POINTS = 30

    def __init__(self):
        self.score = 0
        self.scored_clues = set()
        self.scored_interviews = set()

    def award_clue_points(self, clue_number):
        if clue_number not in self.scored_clues:
            self.scored_clues.add(clue_number)
            self.score += self.CLUE_POINTS
            return self.CLUE_POINTS
        return 0

    def award_interview_points(self, suspect_name):
        if suspect_name not in self.scored_interviews:
            self.scored_interviews.add(suspect_name)
            self.score += self.INTERVIEW_POINTS
            return self.INTERVIEW_POINTS
        return 0

    def validate_accusation(self, selected_suspect, case, clue_count):
        if not selected_suspect:
            return False, "Select a suspect first."
        valid_names = [person["name"] for person in case["suspects"]]
        if selected_suspect not in valid_names:
            return False, "That person is not a suspect in this case."
        if clue_count < self.MINIMUM_CLUES:
            return False, "Collect at least three clues before accusing."
        correct = selected_suspect == case["culprit"]
        if correct:
            self.score += self.CORRECT_ACCUSATION_POINTS
            return True, "Correct accusation! Case solved."
        return True, "Incorrect accusation. Review the evidence and try again."

    def get_score(self):
        return self.score

    def reset(self):
        self.score = 0
        self.scored_clues.clear()
        self.scored_interviews.clear()
