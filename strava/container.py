from dependency_injector import containers, providers

from strava.services.strava_service import StravaService
from strava.services.strava_data_service import StravaDataService
from strava.services.plot_service import PlotService
class Container(containers.DeclarativeContainer):

    config = providers.Configuration(json_files=["./config.json"])

    strava_service = providers.Singleton(
        StravaService,
        config.strava,
        config.cache_file
    )

    strava_data_service = providers.Singleton(
        StravaDataService()
    )

    plot_service = providers.Singleton(
        PlotService,
        strava_data_service
    )