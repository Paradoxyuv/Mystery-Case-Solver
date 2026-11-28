"""Harsh Tyagi: event timeline and investigation activity log."""

class TimelineManager:
    def __init__(self):
        self.activity_log = []

    def get_case_timeline(self, case):
        return list(case.get("timeline", []))

    def record_activity(self, description):
        self.activity_log.append(description)

    def show_activity_log(self):
        if not self.activity_log:
            return ["No investigation actions recorded yet."]
        return [str(i) + ". " + item for i, item in enumerate(self.activity_log, start=1)]

    def reset(self):
        self.activity_log.clear()
