from strava.file.json_cache import JSONCache

class CacheService:

    def __init__(self, config:dict):
        self._config = config
        self._caches = {}

    def get(self, key:str) -> JSONCache:

        if key in self._caches:
            return self._caches[key]

        if key in self._config:
            self._caches[key] = JSONCache(cache_file=self._config[key])
            return self._caches[key]

        raise KeyError