"""Read XML with ElementTree."""

import xml.etree.ElementTree as ET

XML = """
<garage>
  <car id="1"><brand>Toyota</brand><year>2019</year></car>
  <car id="2"><brand>Honda</brand><year>2022</year></car>
</garage>
"""

root = ET.fromstring(XML)
for car in root.iter("car"):
    print(car.get("id"), car.findtext("brand"), car.findtext("year"))
print("Newer than 2020:", [car.get("id") for car in root if int(car.findtext("year")) > 2020])
