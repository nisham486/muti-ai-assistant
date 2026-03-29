events = []

def add_event(event):
    events.append(event)
    return f"Event '{event}' scheduled."

def get_events():
    return events