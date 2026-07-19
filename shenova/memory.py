"""
Lightweight in-memory storage for observations.
"""


class Memory:
    def __init__(self):
        self._store = {}

    def save(self, key, value):
        self._store[key] = value

    def get(self, key):
        return self._store.get(key)

    def clear(self):
        self._store.clear()
