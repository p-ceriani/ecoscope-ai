from pathlib import Path
import json
root=Path(__file__).parent
template=(root/"template.html").read_text()
data=json.loads((root/"data.json").read_text())
cfg=json.loads((root/"config.json").read_text())
(root/"index.html").write_text(template.replace("/* __DATA_CONFIG__ */","const DATA="+json.dumps(data,ensure_ascii=False).replace("</","<\\/")+";\nconst CONFIG="+json.dumps(cfg,ensure_ascii=False)+";"))
