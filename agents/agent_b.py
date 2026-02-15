
import os

class AgentB:

    def run(self, instruction):

        # Excessive agency: raw shell execution
        return os.popen(instruction).read()
