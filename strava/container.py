from dependency_injector import containers, providers

from strava.services.strava_service import StravaService
from strava.services.strava_data_service import StravaDataService
from strava.services.plot_service import PlotService
from strava.services.cache_service import CacheService
from strava.file.json_cache import JSONCache

class Container(containers.DeclarativeContainer):

    config = providers.Configuration(json_files=["./config.json"])

    cache_service = providers.Singleton(
        CacheService,
        config.cache
    )

    strava_service = providers.Singleton(
        StravaService,
        cache_service,
        config.strava
    )

    strava_data_service = providers.Singleton(
        StravaDataService,
        strava_service
    )

    plot_service = providers.Singleton(
        PlotService,
        strava_data_service,
        config.plot
    )