# Plan Pomodoro work/break cycles and log completed focus sessions.
# Practice: dataclasses, datetime, timedelta, and session state tracking.
from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class FocusSession:
    task: str
    work_minutes: int
    break_minutes: int
    started_at: datetime


class PomodoroPlanner:
    def __init__(self, work_minutes=25, break_minutes=5):
        if work_minutes <= 0 or break_minutes <= 0:
            raise ValueError("Durations must be positive integers.")
        self.work_minutes = work_minutes
        self.break_minutes = break_minutes
        self.sessions = []

    def log_session(self, task):
        task = task.strip()
        if not task:
            raise ValueError("Task description cannot be empty.")
        session = FocusSession(task, self.work_minutes, self.break_minutes, datetime.now())
        self.sessions.append(session)
        return session

    def schedule_preview(self, cycles, start=None):
        if not 1 <= cycles <= 12:
            raise ValueError("Cycles must be between 1 and 12.")
        current = start or datetime.now()
        blocks = []
        for idx in range(1, cycles + 1):
            work_end = current + timedelta(minutes=self.work_minutes)
            break_end = work_end + timedelta(minutes=self.break_minutes)
            blocks.append((idx, current, work_end, break_end))
            current = break_end
        return blocks

    def total_focus_minutes(self):
        return sum(s.work_minutes for s in self.sessions)


def main():
    print("Pomodoro Planner - build focus schedules and track completed sessions.")
    planner = PomodoroPlanner()
    while True:
        print("\n1. Preview schedule\n2. Log completed session\n3. View summary\n4. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                cycles = int(input("Number of cycles (1-12): ").strip())
                for idx, start, work_end, break_end in planner.schedule_preview(cycles):
                    print(f"Cycle {idx}: Work {start:%H:%M}-{work_end:%H:%M}, Break {work_end:%H:%M}-{break_end:%H:%M}")
            elif choice == "2":
                session = planner.log_session(input("Completed task: "))
                print(f"Logged '{session.task}' ({session.work_minutes}m).")
            elif choice == "3":
                print(f"Sessions: {len(planner.sessions)}, Total focus: {planner.total_focus_minutes()}m")
                for i, s in enumerate(planner.sessions, 1):
                    print(f"  {i}. {s.task} ({s.work_minutes}m)")
            elif choice == "4":
                break
            else:
                print("Choose an option from 1 to 4.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
