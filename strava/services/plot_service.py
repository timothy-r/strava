import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd
import os

from datetime import datetime

from strava.services.strava_data_service import StravaDataService

class PlotService:

    def __init__(
        self,
        strava_data_service:StravaDataService,
        config:dict
    ):

        self._strava_data_service = strava_data_service
        self._config = config

    def plot_average_speed_of_runs(self):

        runs = self._strava_data_service.get_runs()

        with plt.style.context(self._config['average_speed_of_runs']['context']):

            fig = plt.figure() #create overall container
            ax1 = fig.add_subplot(111) #add a 1 by 1 plot to the figure
            x = np.asarray(runs.distance/1000.0)  #convert data to numpy array

            # calculate speed in km/hr
            # dist = metres, moving_time = seconds

            y = np.asarray(((runs.distance / runs.moving_time) * 60 * 60) / 1000.0)
            # y = np.asarray(runs.average_speed)

            ax1.scatter(x, y, s=5) #plot data points in scatter plot on ax1

            ax1.set_title(self._config['average_speed_of_runs']['title'])
            # ax1.set_ylim([0,5])
            #add trend line
            # x2 = mdates.date2num(x)

            # x2 = x
            # z=np.polyfit(x2,y,1)
            # p=np.poly1d(z)

            self._plot_line(plt=plt, x=x, y=y, colour='#6002bf',style='dotted')
            # plt.plot(x,p(x2),'r--')

            plt.xlabel(self._config['average_speed_of_runs']['x_label'])
            plt.ylabel(self._config['average_speed_of_runs']['y_label'])
            #format the figure and display
            # fig.autofmt_xdate(rotation=45)
            fig.tight_layout()


        fig.show()
        fig.savefig(self._config['average_speed_of_runs']['output'])
        plt.close(fig)


    def plot_average_hr_of_runs(self):

        runs = self._strava_data_service.get_runs_with_hr()

        with plt.style.context(self._config['average_hr_of_runs']['context']):

            fig = plt.figure() #create overall container
            ax1 = fig.add_subplot(111) #add a 1 by 1 plot to the figure
            ax1.set_title(self._config['average_hr_of_runs']['title'])

            # x is date
            x = np.asarray(runs.start_date_local)  #convert data to numpy array

            # y is hr
            y = np.asarray(runs.average_heartrate)

            # y_max is max hr
            y_max = np.asarray(runs.max_heartrate)

            # add a horizontal line for target hr at 130 bpm
            target = np.full(len(x), 130, dtype=int)

            # plot data points in scatter plot on ax1
            ax1.scatter(x, y, c='#bf88f7', label='Average HR', s=5)
            ax1.scatter(x, y_max, c='#fab498', label='Max HR', s=5)

            x2 = mdates.date2num(x)

            self._plot_line(plt, x2, y, '#6002bf', 'dashed')
            self._plot_line(plt, x2, y_max, '#d4440b', 'dashed')
            self._plot_line(plt, x2, target, '#02bf21', 'dotted', 'Target')

            # plt.xlabel('date')
            plt.xlabel(self._config['average_hr_of_runs']['x_label'])
            plt.ylabel(self._config['average_hr_of_runs']['y_label'])
            plt.legend()

            #format the figure and display
            fig.autofmt_xdate(rotation=45)
            fig.tight_layout()

        fig.show()

        image_file = self._config['average_hr_of_runs']['output']
        fig.savefig(image_file)
        plt.close(fig)

    def _plot_line(self, plt, x, y, colour, style, label = None):
        z = np.polyfit(x, y, 1)
        p = np.poly1d(z)
        y2 = p(x)

        plt.plot(x, y2, colour, linestyle=style, label=label)

