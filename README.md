# National Fleet Query

A command-line application to query the 2025 Italian vehicle fleet data set
(motorcycles and buses) by vehicle type and maximum Euro emission standard.

The application loads the data from two CSV files, stores each record as an object
(`Moto` or `Bus`), and returns the top N records with the highest vehicle counts.

## Project structure

```
Vehicles/
├── main.py                  # Command-line interface (argparse)
├── moto.csv                 # Motorcycle data
├── bus.csv                  # Bus data
└── fleet_package/
    ├── __init__.py
    └── fleet_registry.py    # Vehicle, Moto, Bus and FleetRegistry classes
```

## Requirements

- Python 3
- No external libraries: only the standard modules `csv`, `os`, `argparse` and `sys`.

## Usage

Run the program from the root folder of the repository:

```
python3 main.py --top N --type {moto,bus} --max_euro_standard EURO
```

- `--top`: number of records to display
- `--type`: vehicle type, `moto` or `bus`
- `--max_euro_standard`: maximum Euro standard to include (e.g. `0`, `3`, `6B`).
  Valid values depend on the vehicle type: motorcycles go from `0` to `5`,
  buses from `0` to `6E`.

Use `python3 main.py -h` to see the help message.

## Examples

```
$ python3 main.py --top 3 --type moto --max_euro_standard 3
Count: 209070, Type: Moto, Area: ITALIA NORD-OCCIDENTALE, Engine Size: 251 - 750, Euro Std: 3
Count: 198580, Type: Moto, Area: ITALIA NORD-OCCIDENTALE, Engine Size: Fino a 125, Euro Std: 0
Count: 178233, Type: Moto, Area: ITALIA NORD-OCCIDENTALE, Engine Size: 251 - 750, Euro Std: 0
```

```
$ python3 main.py --top 3 --type bus --max_euro_standard 6B
Count: 3047, Type: Bus, Area: ITALIA NORD-OCCIDENTALE, Use Type: Pubblico, Euro Std: 5
Count: 2719, Type: Bus, Area: ITALIA CENTRALE, Use Type: Pubblico, Euro Std: 6
Count: 2505, Type: Bus, Area: ITALIA NORD-OCCIDENTALE, Use Type: Pubblico, Euro Std: 6
```

If the Euro standard is not valid for the chosen vehicle type, the program prints
an error message listing the valid values.

## Author

Letizia Franchini — Lab of Software Project Development, Ca' Foscari University of Venice, AY 2026/27

## Credits

The data set is an excerpt from a much larger one provided by the Automobile Club
of Italy (ACI), representing the state of the Italian vehicle fleet in 2025.
The full data set is publicly available on the ACI Autoritratto page:

https://aci.gov.it/attivita-e-progetti/studi-e-ricerche/autoritratto/

## License

See the [LICENSE](LICENSE) file.