"""Nishant Sharma: case data, suspect records, and case selection logic."""

class CaseManager:
    def __init__(self):
        self.cases = [
            {
                "number": "01", "title": "The Missing USB",
                "object": "USB drive", "incident": "Friday, 7:05 PM",
                "description": "A USB containing final project files disappeared from the computer lab.",
                "culprit": "Riya Patel", "motive": "Revenge over project credit",
                "suspects": [
                    {"name":"Aarav Sharma","role":"Student","statement":"I was in the library."},
                    {"name":"Riya Patel","role":"Student","statement":"I went to the lab to collect my notebook."},
                    {"name":"Dr. Mehta","role":"Faculty","statement":"I was in my office."},
                    {"name":"Kabir Khan","role":"Lab Assistant","statement":"I locked the lab and went to my hostel."},
                    {"name":"Sneha Verma","role":"Student","statement":"I was in the cafeteria."}
                ],
                "clues": [
                    {"title":"Broken cabinet lock","text":"The cabinet was forced open."},
                    {"title":"Access log","text":"Riya entered the laboratory at 6:42 PM."},
                    {"title":"CCTV record","text":"Someone left the laboratory at 6:51 PM."},
                    {"title":"Phone message","text":"A message mentions revenge over project credit."},
                    {"title":"Witness","text":"A student heard Riya arguing about project credit."}
                ],
                "answers": {
                    "Aarav Sharma":["I was in the library.","I focused on my assignment.","I heard there was an argument."],
                    "Riya Patel":["I went to collect my notebook.","I argued about project credit.","I saw the USB on the desk."],
                    "Dr. Mehta":["I was in my office.","I asked them to resolve the disagreement.","I learned about it after 7 PM."],
                    "Kabir Khan":["I locked the lab.","I had no personal disagreement.","The lock was working earlier."],
                    "Sneha Verma":["I was in the cafeteria.","I heard Riya arguing.","I saw someone leave quickly."]
                },
                "timeline":["Afternoon: Riya argued about project credit.","6:42 PM: Riya entered the laboratory.","6:51 PM: Someone left the laboratory.","7:05 PM: The USB was reported missing."]
            },
            {
                "number":"02","title":"The Missing Prototype","object":"robotics prototype",
                "incident":"Tuesday, 6:30 PM",
                "description":"A robotics prototype disappeared from the engineering workshop.",
                "culprit":"Kabir Khan","motive":"Money",
                "suspects":[
                    {"name":"Aarav Sharma","role":"Student","statement":"I was studying in the library."},
                    {"name":"Riya Patel","role":"Student","statement":"I was checking presentation slides."},
                    {"name":"Dr. Mehta","role":"Faculty","statement":"I was reviewing evaluations."},
                    {"name":"Kabir Khan","role":"Workshop Assistant","statement":"I checked the equipment and left."},
                    {"name":"Sneha Verma","role":"Student","statement":"I was in the cafeteria."}
                ],
                "clues":[
                    {"title":"Empty display case","text":"The case was opened with a workshop key."},
                    {"title":"Key register","text":"Kabir signed out the key at 5:55 PM."},
                    {"title":"Loading bay camera","text":"A covered trolley left at 6:18 PM."},
                    {"title":"Payment notification","text":"A buyer offered cash for a prototype."},
                    {"title":"Inventory note","text":"Kabir left the prototype count blank."}
                ],
                "answers":{
                    "Aarav Sharma":["I was in the library.","I had no disagreement.","I heard it was valuable."],
                    "Riya Patel":["I was in the project room.","We were preparing the demonstration.","I saw Kabir with a trolley."],
                    "Dr. Mehta":["I was in my office.","I reminded everyone to secure it.","The key register shows access."],
                    "Kabir Khan":["I checked the workshop.","I had no problem with anyone.","I did not notice anything missing."],
                    "Sneha Verma":["I was in the cafeteria.","I know of no disagreement.","I heard someone wanted to buy it."]
                },
                "timeline":["5:55 PM: Kabir signed out the key.","6:18 PM: A trolley left the workshop.","6:25 PM: Inventory was signed incomplete.","6:30 PM: The prototype was reported missing."]
            },
            {
                "number":"03","title":"The Vanished Presentation","object":"presentation drive",
                "incident":"Thursday, 7:15 PM",
                "description":"A team's final presentation drive disappeared from the seminar room.",
                "culprit":"Aarav Sharma","motive":"Jealousy over team selection",
                "suspects":[
                    {"name":"Aarav Sharma","role":"Student","statement":"I left the seminar room early."},
                    {"name":"Riya Patel","role":"Student","statement":"I was printing notes in the library."},
                    {"name":"Dr. Mehta","role":"Faculty","statement":"I was checking the judging schedule."},
                    {"name":"Kabir Khan","role":"Lab Assistant","statement":"I was helping a student in the computer lab."},
                    {"name":"Sneha Verma","role":"Student","statement":"I was in the cafeteria."}
                ],
                "clues":[
                    {"title":"Computer activity","text":"The drive was removed at 7:02 PM."},
                    {"title":"Room booking","text":"Aarav's team had the room until 7:10 PM."},
                    {"title":"Corridor camera","text":"Aarav left at 7:06 PM carrying a small case."},
                    {"title":"Team chat","text":"A message shows frustration about team leader selection."},
                    {"title":"Witness note","text":"Aarav complained about not being selected."}
                ],
                "answers":{
                    "Aarav Sharma":["I left before 7 PM.","I was disappointed about the decision.","I did not see the drive."],
                    "Riya Patel":["I was printing notes.","I wanted the presentation to go well.","Aarav was upset about selection."],
                    "Dr. Mehta":["I was in my office.","I told the team to cooperate.","The booking sheet shows access."],
                    "Kabir Khan":["I was in the computer lab.","I was not involved.","The computer record shows removal time."],
                    "Sneha Verma":["I was in the cafeteria.","I heard Aarav complain.","I saw someone with a small case."]
                },
                "timeline":["Earlier: Aarav complained about team selection.","7:02 PM: The drive was removed.","7:06 PM: Aarav left carrying a small case.","7:15 PM: The drive was reported missing."]
            }
        ]

    def list_cases(self):
        return [(case["number"], case["title"]) for case in self.cases]

    def get_case(self, number):
        for case in self.cases:
            if case["number"] == str(number).zfill(2):
                return case
        return None

    def suspect_names(self, case):
        return [person["name"] for person in case["suspects"]]
