from pathlib import Path
from cases import groups
here=Path(__file__).parent
def render(t,name):
    maps={
      'ingest':dict(ENTRY='Ingest',SAVE='Save',KEY='trace_id',VAL='ttl_ms',MAX='600',FIELD='TTLMillis'),
      'reserve':dict(ENTRY='Reserve',SAVE='Store',KEY='zone_id',VAL='limit_mb',MAX='900',FIELD='LimitMB'),
      'archive':dict(WITH='WithWriter',OP='Archive',ACTION='archive',ROLE='writer'),
      'lookup':dict(WITH='WithReader',OP='Lookup',ACTION='lookup',ROLE='reader')}
    code=(here/(groups[t]+name+'.txt')).read_text().replace('PKG',t)
    for k,v in maps[t].items():code=code.replace(k,v)
    return code
