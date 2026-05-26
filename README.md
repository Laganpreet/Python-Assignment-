# Delivery Agent Assignment question

This is a Python project that decides which delivery agent should deliver each package.

The program looks at:

- where each warehouse is located
- where each delivery agent is currently located
- where each package has to be delivered

Then it gives every package to the agent who is nearest to that package's warehouse.

## Files In This Project

| File | What it does |
| --- | --- |
| `main.py` | Main Python program. It reads the data, assigns packages, calculates distance, and creates the final report. |
| `data.json` | Input file. It contains warehouses, agents, and packages. |
| `report.json` | Output file. This file is created/updated after running the program. |
| `README.md` | This explanation file. |

## What Problem This Program Solves

Imagine there are many delivery agents in a city.

When a package is ready at a warehouse, we should not randomly choose any agent. It is better to choose the agent who is closest to that warehouse, because this can save travel distance.

This program does the same thing using coordinates like `[x, y]`.

Example:

```json
{"id": "A1", "location": [5, 5]}
```

This means agent `A1` is at position `x = 5` and `y = 5`.

## How The Program Works

### 1. Importing required modules

The program uses:

- `json` to read and write JSON files
- `sqrt` from `math` to calculate distance

### 2. Distance calculation

The function `distance(P1, P2)` calculates the distance between two points.

It uses the Euclidean distance formula:

```text
distance = square root of ((x2 - x1)^2 + (y2 - y1)^2)
```

For example, if one point is `[0, 0]` and another point is `[3, 4]`, the distance is `5`.

### 3. Reading the input data

The program reads `data.json`.

This file has three main parts:

- `warehouses`
- `agents`
- `packages`

### 4. Storing warehouse data

The program converts the warehouse list into a dictionary.

This makes it easy to quickly find a warehouse location using its id.

Example:

```python
warehouses["W1"]
```

This gives the location of warehouse `W1`.

### 5. Preparing agent details

For every agent, the program stores:

- current location
- number of packages delivered
- total distance travelled

At the start, every agent has delivered `0` packages and travelled `0` distance.

### 6. Assigning packages

For each package, the program:

1. Finds the warehouse of that package.
2. Checks which agent is nearest to that warehouse.
3. Assigns the package to that nearest agent.
4. Calculates total distance:

```text
agent to warehouse distance + warehouse to destination distance
```

5. Updates the agent's location to the package destination.

This is important because after delivering one package, the agent is now at the customer's location.

### 7. Creating the report

After all packages are assigned, the program creates `report.json`.

For each agent, the report shows:

- how many packages the agent delivered
- total distance travelled
- efficiency

Efficiency means:

```text
total distance / packages delivered
```

Lower efficiency value is better, because it means the agent travelled less distance per package.

## Example Output

After running the program, `report.json` looks like this:

```json
{
    "A1": {
        "packages_delivered": 2,
        "total_distance": 121.21,
        "efficiency": 60.61
    },
    "A2": {
        "packages_delivered": 2,
        "total_distance": 79.21,
        "efficiency": 39.6
    },
    "A3": {
        "packages_delivered": 1,
        "total_distance": 14.14,
        "efficiency": 14.14
    },
    "best_agent": "A3"
}
```

Here, `A3` is the best agent because the distance per package is the lowest.

## How To Run The Project

Make sure Python is installed on your computer.

Open the project folder in terminal and run:

```bash
python main.py
```

If everything works, you will see:

```text
Report generated successfully
```

Then open `report.json` to see the final result.

## Input Format

The input file is `data.json`.

Warehouse example:

```json
{"id": "W1", "location": [0, 0]}
```

Agent example:

```json
{"id": "A1", "location": [5, 5]}
```

Package example:

```json
{"id": "P1", "warehouse_id": "W1", "destination": [30, 40]}
```

In the package example:

- `id` is the package id
- `warehouse_id` tells from which warehouse the package starts
- `destination` tells where the package has to be delivered

## Important Points

- The program always chooses the nearest agent to the warehouse.
- After delivery, the agent's new location becomes the package destination.
- The best agent is decided by lowest average distance per package.
- The final report is saved in `report.json`.

## Simple Summary

This project is like a mini delivery management system.

It checks the locations of agents and warehouses, gives packages to the nearest agents, calculates the distance travelled, and finally tells which agent performed the best.
