import pandas as pd
from pandas import json_normalize

class StravaDataService:

    def __init__(self):
        self._df = None

    def read_data(self, data) -> None:
        """
            convert raw json data from strava API into a DataFrame
        """
        self._df = json_normalize(data=data)

        # set all column values in the DataFrame
        self._df['start_date_local'] = pd.to_datetime(self._df['start_date_local'])
        self._df['start_time'] = self._df['start_date_local'].dt.time
        self._df['start_date_local'] = self._df['start_date_local'].dt.date

        # print(activities.groupby('type').type.count())

    def get_runs(self) -> pd.DataFrame:
        # extract run data from all activities
        if isinstance(self._df, pd.DataFrame):
            return self._df.loc[self._df['type'] == 'Run']

    def get_runs_with_hr(self) -> pd.DataFrame:
        runs = self.get_runs()
        if isinstance(runs, pd.DataFrame):
            return runs.loc[runs['has_heartrate'] == True]