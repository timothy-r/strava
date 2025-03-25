import requests
import urllib3
import json
import os
import logging

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

from strava.services.cache_service import CacheService


class StravaService:

    def __init__(
        self,
        cache_service:CacheService,
        config:dict,
    ) -> None:

        self._config = config
        self._cache = cache_service.get(config["cache_key"])
        # self._cache_file = cache_file
        self._use_cache = False

    def set_use_cache(self, use_cache:bool) -> None:
        self._use_cache = use_cache

    def get_raw_data(self) -> list:

        if self._use_cache:
            # cached_data = self._read_cache()
            cached_data = self._cache.read()
            if cached_data:
                logging.info("Reading from cached data")
                return cached_data

        access_token = self._get_access_token()
        results = []
        # get all pages available
        p = 1
        while True:
            logging.info("Getting page {}".format(p))
            data = self._get_strava_data(self._config['activites_url'], access_token, items_per_page=200, page=p)

            logging.info("Page {} has {} items".format(p, len(data)))
            p += 1
            if len(data) == 0:
                break
            results += data

        # self._write_cache(results)
        self._cache.write_json(data=results)
        return results

    def _get_access_token(self) -> str:
        # logging.debug(f"Config {self._config}")

        payload = {
            'client_id': self._config['client_id'],
            'client_secret': self._config['client_secret'],
            'refresh_token': self._config['refresh_token'],
            'grant_type': 'refresh_token',
            'f': 'json'
        }
        return requests.post(
            self._config["auth_url"],
            data=payload,
            verify=False
            ).json()['access_token']

    def _get_strava_data(self, activites_url: str, access_token: str, items_per_page:int=200, page:int=1) -> dict:
        # restrict to the last month
        # now = time.time()
        # after = now - (60 * 60 * 24 * 365)
        header = {'Authorization': 'Bearer ' + access_token}
        param = {'per_page': items_per_page, 'page': page}
        return requests.get(activites_url, headers=header, params=param).json()

    def _read_cache(self) -> object:
        logging.debug(f"Cache file {self._cache_file}")

        try:
            if os.path.isfile(self._cache_file):
                with open(self._cache_file) as f:
                    return json.load(f)
            else:
                return None
        except:
            return None

    def _write_cache(self, data: str) -> None:
        with open(self._cache_file, 'w') as f:
            json.dump(data, f)