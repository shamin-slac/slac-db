import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from slac_db.create.lcls_elements import get_lcls_elements_csv
from slac_db import create, db_to_yaml

start_time = time.time()

if __name__ == "__main__":
    #must be done on production
    output = Path(__file__).resolve().parents[1].joinpath(
        "slac_db", "package_data", "test_lcls_elements.csv"
    )
    get_lcls_elements_csv(csv_output=output)
    
    # directory_service can be run on mcclogin.
    #create.directory_service_db()

    #can be done locally with new csv + directory service db:
    #currently takes ~20s
    #create.oracle_db()
    #create.device_db()
    db_to_yaml.write()

print("--- %s seconds ---" % (time.time() - start_time))


