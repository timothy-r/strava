import sys
import logging

from typing import Callable

from dependency_injector.wiring import Provide, inject

from strava.container import Container
from strava.services.strava_service import StravaService
from strava.services.strava_data_service import StravaDataService
from strava.services.plot_service import PlotService

@inject
def main(
    use_cache:bool = False,
    strava_service: StravaService = Provide[Container.strava_service],
    strava_data_service: StravaDataService = Provide[Container.strava_data_service],
    plot_service: PlotService = Provide[Container.plot_service]
) -> None:

    logging.debug(f"main use_cache={use_cache}")

    data = strava_service.get_data(use_cache=use_cache)
    strava_data_service.read_data(data=data)

    # generate output from the data
    plot_service.plot_average_hr(runs=strava_data_service.get_runs_with_hr())


if __name__ == "__main__":
    # logging
    logging.basicConfig(level=logging.DEBUG)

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

    main(use_cache=use_cache)