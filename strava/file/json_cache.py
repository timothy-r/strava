import logging
import os
import json

class JSONCache:

    def __init__(self, cache_file:str):
        self._cache_file = cache_file

    def read_json(self) -> object:

        logging.debug(f"Cache file {self._cache_file}")

        try:
            if os.path.isfile(self._cache_file):
                with open(self._cache_file) as f:
                    return json.load(f)
            else:
                return None
        except:
            return None

    def write_json(self, data: str) -> None:
        with open(self._cache_file, 'w') as f:
            json.dump(data, f)

    def clear(self) -> None:
        os.remove(path=self._cache_file)