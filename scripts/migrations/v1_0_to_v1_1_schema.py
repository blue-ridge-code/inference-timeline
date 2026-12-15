import json, sys
s = json.load(open(sys.argv[1], encoding='utf-8'))
s['$id'] = "inference-timeline.schema.json"
s['description'] += " v1.1 adds predictions, per-node verification and corrections, and quarter dates."
s['$defs']['partialDate']['pattern'] = r"^\d{4}(-(\d{2}(-\d{2})?|Q[1-4]))?$"
s['required'].append('predictions')
nd = s['$defs']['node']['properties']
nd['verified_on'] = {"oneOf":[{"type":"string","format":"date"},{"type":"null"}], "description":"Last date the node was checked against its sources"}
nd['corrections'] = {"type":"array","items":{"type":"object","required":["on","field","source"],"properties":{"on":{"type":"string","format":"date"},"field":{"type":"string"},"was":{},"now":{},"source":{"type":"string"},"note":{"type":"string"}}}}
nd['predictions'] = {"type":"array","items":{"type":"string"}}
nd['caveat_sources'] = {"type":"array","items":{"type":"string"}}
st = s['properties']['story']['items']['properties']
st['duration_s'] = {"type":"number","description":"Suggested beat length for video renders"}
s['properties']['predictions'] = {"type":"array","items":{"$ref":"#/$defs/prediction"}}
s['$defs']['prediction'] = {
 "type":"object",
 "required":["id","claim","made_on","author","nodes","criteria","check_by","status"],
 "properties":{
  "id":{"$ref":"#/$defs/id"},
  "claim":{"type":"string"},
  "made_on":{"type":"string","format":"date"},
  "author":{"type":"string"},
  "drafted_by":{"type":"string"},
  "nodes":{"type":"array","minItems":1,"items":{"$ref":"#/$defs/id"}},
  "criteria":{"type":"array","minItems":1,"items":{"type":"object","required":["id","text","met"],"properties":{
     "id":{"type":"string"},"text":{"type":"string"},"met":{"type":["boolean","null"]},"evidence":{"type":"array","items":{"type":"string"}}}}},
  "check_by":{"type":"string","format":"date"},
  "status":{"enum":["open","confirmed","refuted","partial","withdrawn"]},
  "resolved_on":{"oneOf":[{"type":"string","format":"date"},{"type":"null"}]},
  "resolution_note":{"type":["string","null"]},
  "evidence":{"type":"array","items":{"type":"string"},"description":"Source ids"},
  "supersedes":{"oneOf":[{"$ref":"#/$defs/id"},{"type":"null"}]},
  "likelihood":{"oneOf":[{"type":"null"},{"type":"object","required":["value","source"],"properties":{"value":{"type":"number","minimum":0,"maximum":1},"source":{"type":"string","description":"Source id of an authoritative forecast; never self-assigned"}}}]}
 },
 "allOf":[
  {"if":{"properties":{"status":{"enum":["confirmed","refuted","partial","withdrawn"]}}},"then":{"required":["resolved_on","resolution_note"],"properties":{"resolved_on":{"type":"string"},"resolution_note":{"type":"string"}}}}
 ]
}
json.dump(s, open(sys.argv[2],'w',encoding='utf-8'), indent=2)
