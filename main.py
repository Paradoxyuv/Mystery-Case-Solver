"""Shared launcher: connects the five members' modules into one playable game."""
import tkinter as tk
from tkinter import messagebox, simpledialog
from nishant_case_manager import CaseManager
from ankur_interview_manager import InterviewManager
from yuvraj_evidence_manager import EvidenceManager
from harsh_timeline_manager import TimelineManager
from aryan_game_rules import GameRules


class MysteryCaseSolver:
    def __init__(self, root):
        self.root = root
        self.root.title("Mystery Case Solver - Team Project")
        self.root.geometry("780x620")
        self.root.configure(bg="#14212b")
        self.cases = CaseManager()
        self.interviews = InterviewManager()
        self.evidence = EvidenceManager()
        self.timeline = TimelineManager()
        self.rules = GameRules()
        self.case = None
        self.build_screen()

    def build_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.root.configure(bg="#14212b")
        tk.Label(self.root, text="MYSTERY CASE SOLVER", font=("Arial", 23, "bold"),
                 bg="#14212b", fg="#b7ef5a").pack(pady=18)
        self.status = tk.Label(self.root, text=self.case["title"] if self.case else "Choose a case",
                               bg="#14212b", fg="white", font=("Arial", 12))
        self.status.pack(pady=5)
        area = tk.Frame(self.root, bg="#1d303e", padx=18, pady=18)
        area.pack(fill="both", expand=True, padx=22, pady=15)
        self.area = area
        if self.case is None:
            tk.Label(area, text="Select a mystery to investigate", bg="#1d303e",
                     fg="white", font=("Arial", 15)).pack(pady=12)
            for number, title in self.cases.list_cases():
                tk.Button(area, text=number + " - " + title,
                          command=lambda n=number: self.start_case(n),
                          width=45, pady=8).pack(pady=6)
        else:
            tk.Label(area, text=self.case["description"], wraplength=680,
                     bg="#1d303e", fg="white", font=("Arial", 11)).pack(pady=8)
            buttons = [
                ("View suspects and statements", self.show_suspects),
                ("Collect a clue", self.collect_clue),
                ("Interview a suspect", self.interview),
                ("View evidence board", self.show_evidence),
                ("View case timeline", self.show_timeline),
                ("Make final accusation", self.accuse),
                ("Show score", self.show_score),
                ("Choose another case", self.choose_another)
            ]
            for label, action in buttons:
                tk.Button(area, text=label, command=action, width=42, pady=6).pack(pady=3)
            tk.Label(area, text="Clues: " + str(self.evidence.clue_count()) +
                     "     Score: " + str(self.rules.get_score()),
                     bg="#1d303e", fg="#b7ef5a", font=("Arial", 12, "bold")).pack(pady=10)

    def start_case(self, number):
        self.case = self.cases.get_case(number)
        self.reset_progress()
        self.build_screen()

    def reset_progress(self):
        self.interviews.reset()
        self.evidence.reset()
        self.timeline.reset()
        self.rules.reset()

    def choose_another(self):
        self.case = None
        self.reset_progress()
        self.build_screen()

    def show_suspects(self):
        lines = [s["name"] + " (" + s["role"] + "): " + s["statement"]
                 for s in self.case["suspects"]]
        messagebox.showinfo("Suspects", "\n\n".join(lines))

    def collect_clue(self):
        number = simpledialog.askinteger("Collect clue", "Enter clue number (1-5):",
                                         minvalue=1, maxvalue=len(self.case["clues"]))
        if number is None:
            return
        ok, message = self.evidence.collect_clue(self.case, number)
        if ok:
            self.rules.award_clue_points(number)
            self.timeline.record_activity("Collected clue " + str(number))
        messagebox.showinfo("Evidence", message)
        self.build_screen()

    def interview(self):
        names = self.cases.suspect_names(self.case)
        name = simpledialog.askstring("Interview", "Enter suspect name:\n" + ", ".join(names))
        if not name:
            return
        name = next((n for n in names if n.lower() == name.strip().lower()), None)
        if name is None:
            messagebox.showwarning("Interview", "That suspect is not in this case.")
            return
        q = simpledialog.askinteger("Interview", "Choose question 1, 2 or 3:", minvalue=1, maxvalue=3)
        if q is None:
            return
        answer = self.interviews.ask_question(self.case, name, q)
        if answer not in ("This suspect is not part of the selected case.",
                          "Choose a question number from 1 to 3.",
                          "No answer is available for this question."):
            self.rules.award_interview_points(name)
            self.timeline.record_activity("Interviewed " + name)
        messagebox.showinfo("Suspect answer", answer)
        self.build_screen()

    def show_evidence(self):
        board = self.evidence.evidence_board(self.case)
        if not board:
            messagebox.showinfo("Evidence board", "No clues collected yet.")
            return
        lines = [str(item["number"]) + ". " + item["title"] + "\n" + item["text"]
                 for item in board]
        messagebox.showinfo("Evidence board", "\n\n".join(lines))

    def show_timeline(self):
        lines = self.timeline.get_case_timeline(self.case)
        lines += ["", "YOUR INVESTIGATION", *self.timeline.show_activity_log()]
        messagebox.showinfo("Timeline", "\n".join(lines))

    def accuse(self):
        name = simpledialog.askstring("Final accusation", "Who took the " + self.case["object"] + "?")
        if name is None:
            return
        valid_name = next((n for n in self.cases.suspect_names(self.case)
                           if n.lower() == name.strip().lower()), None)
        ok, message = self.rules.validate_accusation(valid_name, self.case,
                                                      self.evidence.clue_count())
        if not ok:
            messagebox.showwarning("Accusation", message)
            return
        if valid_name == self.case["culprit"]:
            self.timeline.record_activity("Solved the case correctly")
            message += "\nMotive: " + self.case["motive"]
        else:
            message += "\nCorrect culprit: " + self.case["culprit"]
        messagebox.showinfo("Result", message + "\nScore: " + str(self.rules.get_score()))
        self.build_screen()

    def show_score(self):
        messagebox.showinfo("Score", "Current score: " + str(self.rules.get_score()))

if __name__ == "__main__":
    root = tk.Tk()
    app = MysteryCaseSolver(root)
    root.mainloop()
