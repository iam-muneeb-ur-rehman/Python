"""Connect generators into a pipeline."""

LOG = ["GET /home 200", "GET /admin 403", "POST /login 200", "GET /secret 403"]


def parse(lines):
    for line in lines:
        method, path, status = line.split()
        yield {"method": method, "path": path, "status": int(status)}


def only_errors(records):
    return (record for record in records if record["status"] >= 400)


def paths(records):
    return (record["path"] for record in records)


print(list(paths(only_errors(parse(LOG)))))
