import pandas as pd
import matplotlib.pyplot as plt


class ChartGenerator:

    def generate_charts(self):

        df = pd.read_csv(
            "data/vehicle_logs.csv"
        )

        plt.figure(figsize=(8, 5))

        plt.plot(
            df["Latitude"],
            label="Latitude"
        )

        plt.plot(
            df["Longitude"],
            label="Longitude"
        )

        plt.legend()

        plt.title(
            "Vehicle Location History"
        )

        plt.savefig(
            "outputs/location_chart.png"
        )

        plt.close()

        plt.figure(figsize=(8, 5))

        plt.plot(
            df["TheftStatus"]
        )

        plt.title(
            "Theft Detection Status"
        )

        plt.savefig(
            "outputs/theft_chart.png"
        )

        plt.close()

        print("Charts Generated")