from agents.task_agent import add_task
from agents.calendar_agent import add_event
from agents.notes_agent import add_note

def handle_request(user_input):
    
    if "task" in user_input.lower():
        return add_task(user_input)

    elif "event" in user_input.lower():
        return add_event(user_input)

    elif "note" in user_input.lower():
        return add_note(user_input)

    else:
        return "I didn't understand. Try task, event, or note."