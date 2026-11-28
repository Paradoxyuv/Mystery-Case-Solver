# Mystery Case Solver

## Project Overview
Mystery Case Solver is a Python desktop investigation game. Players select a mystery, examine clues, interview suspects, review the investigation timeline, and make a final accusation.

## Features
- Three mystery cases with different suspects, clues, motives, and timelines
- Suspect information and interview questions
- Clue collection with duplicate-clue prevention
- Evidence board showing collected clues
- Case timeline and investigation activity history
- Score tracking and final accusation validation
- Graphical interface built with Python Tkinter

## Technologies Used
- Python 3
- Tkinter (Python GUI library)

## Team Members and Module Responsibilities
| Team member | Module | Responsibility |
|---|---|---|
| Nishant Sharma | `nishant_case_manager.py` | Case data, suspect records, and case selection |
| Ankur Sharma | `ankur_interview_manager.py` | Suspect interviews, answers, and interview history |
| Yuvraj Dua | `yuvraj_evidence_manager.py` | Clue collection, duplicate prevention, and evidence board |
| Harsh Tyagi | `harsh_timeline_manager.py` | Case timeline and investigation activity log |
| Aryan Sinha | `aryan_game_rules.py` | Scoring, validation, and accusation rules |

`main.py` connects the modules and launches the game.

## How to Run
1. Install Python 3.
2. Keep `main.py` and all five module files in the same folder.
3. Open a terminal or command prompt in that folder.
4. Run:

```bash
python main.py
```

Tkinter is required for the graphical interface and is included with many standard Python installations.

## How to Play
1. Select one of the available mystery cases.
2. Review the suspect statements.
3. Collect clues and examine the evidence board.
4. Interview suspects using the available questions.
5. Review the case timeline and your investigation history.
6. Collect at least three clues before making a final accusation.
7. Check your result and score.

## Project Structure
```text
Mystery-Case-Solver/
├── README.md
├── main.py
├── nishant_case_manager.py
├── ankur_interview_manager.py
├── yuvraj_evidence_manager.py
├── harsh_timeline_manager.py
└── aryan_game_rules.py
```
