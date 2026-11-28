"""Yuvraj Dua: clue discovery, duplicate prevention, and evidence board."""

class EvidenceManager:
    def __init__(self):
        self.collected = []

    def collect_clue(self, case, clue_number):
        if not isinstance(clue_number, int) or not 1 <= clue_number <= len(case["clues"]):
            return False, "Invalid clue number."
        index = clue_number - 1
        if index in self.collected:
            return False, "You have already collected this clue."
        self.collected.append(index)
        clue = case["clues"][index]
        return True, "Collected: " + clue["title"] + " — " + clue["text"]

    def evidence_board(self, case):
        board = []
        for index in self.collected:
            clue = case["clues"][index]
            board.append({"number": index + 1, "title": clue["title"], "text": clue["text"]})
        return board

    def clue_count(self):
        return len(self.collected)

    def reset(self):
        self.collected.clear()
