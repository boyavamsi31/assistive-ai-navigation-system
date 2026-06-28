import os
from dotenv import load_dotenv
import openrouteservice

load_dotenv()

API_KEY = os.getenv("ORS_API_KEY")

client = openrouteservice.Client(key=API_KEY)


def search_place(place):

    try:

        result = client.pelias_search(
            text=place,
            size=1
        )

        features = result["features"]

        if len(features) == 0:
            return None

        return features[0]["geometry"]["coordinates"]

    except Exception as e:

        print(e)

        return None


def get_route(start, destination):

    try:

        route = client.directions(
            coordinates=[start, destination],
            profile="driving-car",
            format="geojson",
            instructions=True
        )

        return route

    except Exception as e:

        print(e)

        return None


def get_directions(route):

    directions = []

    steps = route["features"][0]["properties"]["segments"][0]["steps"]

    for step in steps:

        directions.append(step["instruction"])

    return directions