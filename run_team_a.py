from database import create_database
from team_a.equipment import add_prototype_equipment
from team_a.emissions import add_emission_factor
from team_a.ingest import load_csv, insert_measurements


DB_PATH = "measurements.db"


def run_pipeline():

    create_database(DB_PATH)

    add_prototype_equipment(DB_PATH)

    add_emission_factor(DB_PATH)

    measurements = load_csv(
        "data.csv"
    )

    insert_measurements(
        measurements,
        DB_PATH,
    )


if __name__ == "__main__":
    run_pipeline()