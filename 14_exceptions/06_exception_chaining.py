"""Keep the original cause with raise ... from."""


class ConfigError(Exception):
    pass


def read_port(settings):
    try:
        return int(settings["port"])
    except (KeyError, ValueError) as error:
        raise ConfigError("the port setting is missing or invalid") from error


try:
    read_port({"port": "eighty"})
except ConfigError as error:
    print("Error:", error)
    print("Cause:", repr(error.__cause__))
