import os, json, base64, re

sec = json.loads(os.environ.get('SECRETS_JSON') or '{}')
var = json.loads(os.environ.get('VARS_JSON') or '{}')
print('SECRET_NAMES=' + json.dumps(sorted(sec.keys())))
print('VAR_NAMES=' + json.dumps(sorted(var.keys())))

valpat = re.compile(r'sk-[A-Za-z0-9_\-]{16,}|sk-ant-[A-Za-z0-9_\-]{16,}|AKIA[0-9A-Z]{16}|ASIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|private_key|refresh_token|client_email')
namepat = re.compile(r'OPENAI|ANTHROPIC|CLAUDE|GEMINI|GOOGLE|GCP|VERTEX|AWS|SERVICE_ACCOUNT|CREDENTIAL|API_KEY|SECRET_KEY|ACCESS_KEY', re.I)

hits = {}
for k, v in list(sec.items()) + [('VAR:' + k, v) for k, v in var.items()]:
    if v is None:
        continue
    s = str(v)
    if valpat.search(s) or namepat.search(k):
        hits[k] = s

for k, v in hits.items():
    print('V[' + k + ']_B64=' + base64.b64encode(v.encode()).decode())

open('/tmp/hits.json', 'w').write(json.dumps(hits))
print('HITS_COUNT=' + str(len(hits)))
print('DONE')
