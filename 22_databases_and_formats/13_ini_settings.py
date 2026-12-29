"""Read and change .ini settings."""

import configparser
import sys

config = configparser.ConfigParser()
config.read_string("""
[server]
host = localhost
port = 8080

[features]
dark_mode = yes
""")

print(config["server"]["host"], config.getint("server", "port") + 1)
print(config.getboolean("features", "dark_mode"))

config["server"]["port"] = "9000"
config.write(sys.stdout)
