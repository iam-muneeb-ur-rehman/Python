"""Factory: choose the class from a name."""

import json


class JsonWriter:
    def write(self, data):
        return json.dumps(data)


class CsvWriter:
    def write(self, data):
        return ",".join(data) + "\n" + ",".join(map(str, data.values()))


WRITERS = {"json": JsonWriter, "csv": CsvWriter}


def make_writer(kind):
    if kind not in WRITERS:
        raise ValueError(f"no writer for {kind!r}")
    return WRITERS[kind]()


row = {"id": 7, "name": "Ali"}
for kind in ("json", "csv"):
    print(make_writer(kind).write(row))
