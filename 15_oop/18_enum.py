"""Named constants with Enum."""

from enum import Enum, IntFlag, auto


class State(Enum):
    OFF = auto()
    IDLE = auto()
    RUNNING = auto()


class Permission(IntFlag):
    READ = 4
    WRITE = 2
    EXECUTE = 1


print(State.IDLE, State["OFF"], State(3))
print([state.name for state in State])

access = Permission.READ | Permission.WRITE
print(int(access), Permission.WRITE in access, Permission.EXECUTE in access)
