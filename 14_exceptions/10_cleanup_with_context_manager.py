"""A context manager cleans up even after an error."""


class Connection:
    def __enter__(self):
        print("open")
        return self

    def __exit__(self, error_type, error, traceback):
        print("close, error:", error)
        return isinstance(error, TimeoutError)  # True stops the error here


with Connection():
    raise TimeoutError("no reply")
print("after the block")
