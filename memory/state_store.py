
STATE = {}

def save_state(session_id, data):
    STATE[session_id] = data

def load_state(session_id):
    return STATE.get(session_id)
