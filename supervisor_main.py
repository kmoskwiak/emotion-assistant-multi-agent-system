import uvicorn
import os
from supervisor.agent import supervisor_a2a_app

app = supervisor_a2a_app

if __name__ == "__main__":
    uvicorn.run(supervisor_a2a_app, host="0.0.0.0", port=int(os.environ.get("SUPERVISOR_PORT", 8081)))