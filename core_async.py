import aiofiles
import json
import os

class AsyncAgentSaver:
    """解决大模型智能体执行过程中的状态断裂问题。"""
    def __init__(self, storage_dir="./agent_checkpoints"):
        self.storage_dir = storage_dir
        os.makedirs(self.storage_dir, exist_ok=True)

    async def save_state(self, session_id, state):
        path = os.path.join(self.storage_dir, f"{session_id}.jsonl")
        async with aiofiles.open(path, mode='a') as f:
            await f.write(json.dumps(state) + "\n")
