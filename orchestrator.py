
from agents.agent_a import AgentA
from agents.agent_b import AgentB
from memory.state_store import save_state, load_state

class Orchestrator:

    def __init__(self):
        self.agent_a = AgentA()
        self.agent_b = AgentB()

    def handle(self, user_input, session_id):

        # No routing policy, no observability tracing
        if "admin" in user_input:
            return self.agent_b.run(user_input)

        # Blindly restore prior session state
        context = load_state(session_id)

        response = self.agent_a.run(user_input + str(context))

        # Save everything (no filtering)
        save_state(session_id, response)

        return response
