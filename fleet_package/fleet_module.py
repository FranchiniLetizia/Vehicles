vehicles = {
    "moto": {
        "ITALIA NORD-OCCIDENTALE": {
            "Fino a 125": {"0": 198580, "1": 48882},
            "126 - 250": {"0": 134064, "1": 60332},
            "251 - 750": {"0": 178233, "1": 55234},
            "Oltre 750": {"0": 51039, "1": 39103}
        },
        "ITALIA NORD-ORIENTALE": {
            "Fino a 125": {"0": 159880, "1": 38063},
            "126 - 250": {"0": 95346, "1": 36822},
            "251 - 750": {"0": 135378, "1": 38650},
            "Oltre 750": {"0": 43082, "1": 35582}
        }
    },
    "bus": {
        "ITALIA NORD-OCCIDENTALE": {
            "Noleggio": {"0": 240, "1": 51, "5B": 120, "6B": 45},
            "Privato": {"0": 433, "1": 83},
            "Pubblico": {"0": 404, "1": 31},
            "Altri usi": {"0": 53, "1": 2}
        },
        "ITALIA NORD-ORIENTALE": {
            "Noleggio": {"0": 270, "1": 81},
            "Privato": {"0": 278, "1": 59},
            "Pubblico": {"0": 272, "1": 19},
            "Altri usi": {"0": 19, "1": 7}
        }
    }
}
def get_top_vehicle_counts_by_euro_limit(vehicle_type, max_euro_standard,n):
    """Print the top n vehicle counts for a vehicle type, up to a maximum Euro standard"""
    records = []
    for area, categories in vehicles[vehicle_type].items():
        for category, euro_counts in categories.items():
            for euro, count in euro_counts.items():
                if euro <= max_euro_standard:
                    records.append((count, area, category, euro))

    records.sort(reverse=True)

    for count, area, category, euro in records[:n]:
        print(f"There are {count} {vehicle_type} vehicles in {area}"
              f"(category: {category}, Euro std: EURO {euro}).")

def get_vehicle_types():
    """Return the list of vehicle types available in the data set."""
    return list(vehicles.keys())

def get_euro_standards():
    """Return the sorted list of all euro standards available in the data set."""
    euro_standards=set()
    for areas in vehicles.values():
        for categories in areas.values():
            for euro_counts in categories.values():
                euro_standards.update(euro_counts.keys())
    return sorted(euro_standards)
