import argparse
from fleet_package.fleet_module import(
    get_top_vehicle_counts_by_euro_limit,
    get_vehicle_types,
    get_euro_standards,
)

def main():
    parser = argparse.ArgumentParser(
        description="Query top vehicle counts by type and emiussion standard from the national fleet data set"
    )
    parser.add_argument(
        "--top",
        type=int,
        required=True,
        help="Number of top records to display (e.g., 3)",
    )
    parser.add_argument(
        "--type",
        choices=get_vehicle_types(),
        required=True,
        help="Type of vehicle to query (choose from: moto, bus)",
    )
    parser.add_argument(
        "--max_euro_standard",
        choices=get_euro_standards(),
        required=True,
        help="Maximum Euro emission standard upper limit (e.g., 0, 1)",
    )
    args = parser.parse_args()
    get_top_vehicle_counts_by_euro_limit(args.type, args.max_euro_standard, args.top)

if __name__ == "__main__":
    main()