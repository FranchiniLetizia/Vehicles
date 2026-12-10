import argparse
import sys
from fleet_package.fleet_registry import FleetRegistry
def main():
    registry = FleetRegistry.load_from_csv()
    parser = argparse.ArgumentParser(
        description="Query top vehicle counts by type and emission standard from the national fleet data set."
        )
    parser.add_argument(
        "--type",
        choices=["moto","bus"],
        required=True,
        help="Type of vehicle to query (choose from: moto, bus)",
        )
    parser.add_argument(
        "--max_euro_standard",
        required=True,
        help="Maximum Euro emission standard upper limit (e.g., 0, 3, 6B)",
        )
    parser.add_argument(
        "--top",
        type=int,
        required=True,
        help="Number of top records to display (e.g., 3)",
        )
    args =parser.parse_args()
    max_euro = args.max_euro_standard.upper()
    if not registry.validate_euro(args.type, max_euro):
        valid=",".join(registry.get_valid_euros(args.type))
        print(f"Error: '{args.max_euro_standard}' is not a valid Euro standard for {args.type}. Valid values are: {valid}")
        sys.exit(1)
    results = registry.get_top_vehicle_counts_by_euro_limit(args.type, args.top, max_euro)
    if not results:
        print("No matching records found")
    else:
        for vehicle in results:
            print(vehicle)

if __name__ == "__main__":
    main()