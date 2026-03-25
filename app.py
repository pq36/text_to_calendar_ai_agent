from agents.planner_agent import PlannerAgent
from agents.calendar_agent import CalendarAgent


def main():
    planner = PlannerAgent()
    calendar = CalendarAgent()

    print("\n📅 AI Calendar Agent (Gemini Powered)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        # 🧠 Step 1: Convert text → event
        event_data = planner.plan(user_input)
        print("\n🧠 Extracted:", event_data)

        if "error" in event_data:
            print("❌ Error:", event_data["raw"])
            continue

        # 📅 Step 2: Create calendar event
        link = calendar.create_event(event_data)

        print("\n✅ Event Created:", link)


if __name__ == "__main__":
    main()