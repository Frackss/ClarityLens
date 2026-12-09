"""Run this yourself in Terminal. Key input is hidden and never printed."""
import getpass,os
from pathlib import Path
p=Path(__file__).resolve().parent/'.env'
if p.exists():
    raise SystemExit('A local .env already exists. Edit it privately; this helper will not overwrite it.')
print('Configure Perplexity for synthetic ClarityLens reflections. This does not make an API call.')
key=getpass.getpass('Perplexity API key (hidden): ').strip()
model=input('Perplexity model ID with JSON-schema support: ').strip()
if not key or not model or any(c in key+model for c in '\r\n'):
    raise SystemExit('A key and model ID are required.')
fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
with os.fdopen(fd,'w') as f:f.write('AI_PROVIDER=perplexity\nPERPLEXITY_API_KEY='+key+'\nPERPLEXITY_MODEL='+model+'\n')
print('Saved private local configuration. Restart app.py. Never upload .env.')
