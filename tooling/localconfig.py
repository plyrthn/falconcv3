# SPDX-License-Identifier: Unlicense
"""PICO Neo 3's settings in .env (FALCONCV3_ keys; env.example lists them).

What every Qualcomm Android headset names (serials, the EDL backup, the Firehose loader, the tools) is
overpressure's DeviceSettings; the headset adds only its own fields here. Its private files are in its own
folders, backup/falconcv3/ and assets/falconcv3/ (CODENAME), so that other headsets share the computer.
"""

from __future__ import annotations

from dataclasses import dataclass

from overpressure.api.v2 import localconfig as _base


@dataclass
class Settings(_base.DeviceSettings):
    """One headset's settings: its serials, its backup and the private files its workflow uses."""

    PREFIX = "FALCONCV3_"
    CODENAME = "falconcv3"  #: its backups and private files in backup/falconcv3/ and assets/falconcv3/


def load() -> Settings:
    """Return the settings from .env and the environment."""
    return _base.load(Settings)
