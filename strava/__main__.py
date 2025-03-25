import sys
import logging

from typing import Callable

from dependency_injector.wiring import Provide, inject

from strava.container import Container
from strava.services.strava_service import StravaService

@inject
def main(
    use_cache:bool = False,
    strava_service: StravaService = Provide[Container.strava_service]
) -> None:
    logging.debug(f"main {use_cache}")

    strava_service.get_data()


if __name__ == "__main__":

    container = Container()

    container.config.from_json("./config.json")

    container.init_resources()
    container.wire(modules=[__name__])

    # logging
    logging.basicConfig(level=logging.DEBUG)

    args = sys.argv
    # remove the module name
    args.pop(0)
    if len(args) > 0:
        use_cache = bool(int(args.pop(0)) != 0)
    else:
        use_cache = False

    main(use_cache=use_cache)