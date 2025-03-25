import sys
import logging

from dependency_injector.wiring import Provide, inject

from strava.container import Container
from strava.services.strava_service import StravaService
from strava.services.plot_service import PlotService

@inject
def main(
    use_cache:bool = False,
    strava_service: StravaService = Provide[Container.strava_service],
    plot_service: PlotService = Provide[Container.plot_service]
) -> None:

    logging.debug(f"main use_cache={use_cache}")

    strava_service.set_use_cache(use_cache=use_cache)

    # generate output from the data
    plot_service.plot_average_hr_of_runs()


if __name__ == "__main__":
    # logging
    logging.basicConfig(level=logging.INFO)

    container = Container()

    container.init_resources()
    container.wire(modules=[__name__])

    args = sys.argv
    # remove the module name
    args.pop(0)
    if len(args) > 0:
        use_cache = bool(int(args.pop(0)) != 0)
    else:
        use_cache = False

    if not use_cache:
        config = container.config()
        # logging.info(config)
        cache = container.cache_service().get(config["strava"]["cache_key"])
        cache.clear()

    main(use_cache=use_cache)