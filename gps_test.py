from gps_navigation import search_place, get_route, get_directions

current_location = search_place("Agiripalli")

destination = search_place("Vijayawada Railway Station")

route = get_route(current_location, destination)

if route:

    directions = get_directions(route)

    print()

    print("TURN BY TURN DIRECTIONS")

    print("------------------------")

    for direction in directions:

        print(direction)

else:

    print("Route Not Found")