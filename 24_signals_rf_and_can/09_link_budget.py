"""Will the signal arrive? A link budget for a radio link."""

import math

SENSITIVITY_DBM = -85


def received_dbm(power_dbm, gains_db, losses_db, km, mhz):
    path_loss = 20 * math.log10(km) + 20 * math.log10(mhz) + 32.44
    return power_dbm + gains_db - losses_db - path_loss


for km in (1, 5, 20):
    level = received_dbm(power_dbm=20, gains_db=28, losses_db=2, km=km, mhz=5800)
    print(f"{km:>2} km: {level:.1f} dBm, margin {level - SENSITIVITY_DBM:.1f} dB")
