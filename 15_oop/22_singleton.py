"""Singleton: every call returns the same object."""


class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.values = {}
        return cls._instance


Settings().values["theme"] = "dark"
print(Settings().values, Settings() is Settings())
