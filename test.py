from pprint import pprint

from quality.quality_gate import quality_gate

result = quality_gate("sample.png")

pprint(result)