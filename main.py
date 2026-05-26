# We will import the Json file
import json
from math import sqrt


# I have used the Euclidean distance formula to calculate the distance between two points
def distance(P1, P2):

    return sqrt(
        (P2[0] - P1[0]) ** 2 +
        (P2[1] - P1[1]) ** 2
    )


# Data loading
with open('data.json', 'r') as file:

    data = json.load(file)


# Conversion List into Dictionary for faster access
warehouses = {}

for warehouse in data['warehouses']:

    warehouses[
        warehouse['id']
    ] = warehouse['location']


# Initialization of agents 
stats = {}

for agent in data['agents']:

    stats[agent['id']] = {

        'location': agent['location'],

        'packages': 0,

        'distance': 0
    }


# Package assignment to agent and distance calculation
for package in data['packages']:

    warehouse_location = warehouses[
        package['warehouse_id']
    ]

    destination = package['destination']

    best_agent = None

    min_distance = float('inf')


    # Now we will find the nearest agent to the warehouse for the pickip.
    for agent_id, info in stats.items():

        d = distance(
            info['location'],
            warehouse_location
        )

        if d < min_distance:

            min_distance = d

            best_agent = agent_id


    # Distance is measured from the warehouse to the customer location
    delivery_distance = distance(
        warehouse_location,
        destination
    )

    total_distance = (
        min_distance +
        delivery_distance
    )


    # it will choose the agent who is nearest to the warehouse for pickup and then deliver the package to the customer.
    stats[best_agent]['packages'] += 1

    stats[best_agent]['distance'] += total_distance

    stats[best_agent]['location'] = destination


# report Genreated
report = {}

best_agent = None

best_efficiency = float('inf')


for agent_id, info in stats.items():

    if info['packages'] > 0:

        efficiency = (
            info['distance'] /
            info['packages']
        )

    else:

        efficiency = 0


    report[agent_id] = {

        'packages_delivered': info['packages'],

        'total_distance': round(
            info['distance'],
            2
        ),

        'efficiency': round(
            efficiency,
            2
        )
    }


    # Find the most efficient agent based on the lowest distance per package delivered, considering only those who have delivered at least one package.
    if (
        info['packages'] > 0 and
        efficiency < best_efficiency
    ):

        best_efficiency = efficiency

        best_agent = agent_id


report['best_agent'] = best_agent


# Output the report to a JSON file
with open('report.json', 'w') as file:

    json.dump(report, file, indent=4)


print("Report generated successfully")