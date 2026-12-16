"""Request the fixed public PostgreSQL suite from this session's local test coordinator."""
import json, time, uuid
from pathlib import Path
folder=Path(__file__).resolve().parent/'.git/repo-foundry'
key=uuid.uuid4().hex
(folder/(key+'.request')).touch()
reply=folder/(key+'.reply')
for _ in range(500):
    if reply.is_file():
        result=json.loads(reply.read_text())
        print(result['text'])
        raise SystemExit(0 if result['ok'] else 1)
    time.sleep(.2)
raise SystemExit('Coordinator response unavailable. Verification incomplete.')
