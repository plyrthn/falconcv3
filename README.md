# PICO Neo 3

[![Newest release](https://img.shields.io/github/v/release/overpressure/falconcv3?include_prereleases&label=release&color=2a66ec)](https://github.com/overpressure/falconcv3/releases)
[![CI on main](https://github.com/overpressure/falconcv3/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/overpressure/falconcv3/actions/workflows/ci.yml?query=branch%3Amain)
[![Chat: the PICO Neo 3 room on Matrix](https://img.shields.io/badge/chat-PICO%20Neo%203%20room-2a66ec?logo=matrix&logoColor=white)](https://matrix.to/#/#overpressure-falconcv3:matrix.org)

**Linux and Valve's SteamVR on PICO Neo 3, installed with
[overpressure](https://github.com/overpressure/overpressure).** It replaces the headset's stock system with a
system built on Valve's Steam Frame software: SteamVR, the Steam client and its games run on the headset itself,
without a PC. The way back to the stock system is part of it.

| | |
| --- | --- |
| **Status** | In development: nothing to install yet |
| **Newest release** | none yet |
| **Your headset** | PICO Neo 3; the stock system versions it needs follow with the first release |
| **Your computer** | Windows ❔ · Linux ❔ · macOS ❔ |
| **Tested on** | no headset yet |

> [!WARNING]
> Installing will erase the stock system's apps and data. The installer makes a full backup first: it is your
> way back, so keep it safe.

## What works

✅ Works · 🟡 Works, with limits · ❌ Doesn't work yet · ❔ Not tested yet · ➖ Not on this headset

### Display and comfort

| Feature | | Notes |
| --- | --- | --- |
| Both displays | ❔ | |
| Lens distance (IPD) | ❔ | |
| Standby when taken off | ❔ | |
| Cooling | ❔ | |

### Tracking

| Feature | | Notes |
| --- | --- | --- |
| Head tracking (6DoF) | ❔ | |
| Controller tracking | ❔ | |
| Hand tracking | ❔ | |
| Eye tracking | ❔ | |
| Room setup and boundary | ❔ | |
| Passthrough (room view) | ❔ | |

### Controllers

| Feature | | Notes |
| --- | --- | --- |
| Buttons, sticks and triggers | ❔ | |
| Vibration | ❔ | |
| Battery level | ❔ | |
| Pairing | ❔ | |

### Sound

| Feature | | Notes |
| --- | --- | --- |
| Speakers and volume | ❔ | |
| Microphone | ❔ | |
| Headphone jack | ❔ | |

### Connections and power

| Feature | | Notes |
| --- | --- | --- |
| Wi-Fi | ❔ | |
| Bluetooth | ❔ | |
| Battery and charging | ❔ | |
| Sleep | ❔ | |
| Battery life | ❔ | |

### Games and apps

| Feature | | Notes |
| --- | --- | --- |
| Steam store and library | ❔ | |
| Linux games | ❔ | |
| Windows games (Proton) | ❔ | |
| Android apps | ❔ | |
| PC VR over Steam Link | ❔ | |
| Video playback | ❔ | |

### Installing

| Feature | | Notes |
| --- | --- | --- |
| Install | ❔ | |
| Upgrade to a new release | ❔ | |
| Back to the stock system | ❔ | |

Everything that is still open: [the issues](https://github.com/overpressure/falconcv3/issues).

## What you need

- PICO Neo 3, charged.
- A USB-C cable that carries data, not only power.
- A computer with Windows, Linux or macOS and an internet connection.

## Install

There is no release to install yet. Once there is:

1. Download [the overpressure app](https://github.com/overpressure/overpressure#quick-start) for your computer
   and start it.
2. Accept the disclaimer, add PICO Neo 3 with **+** and open it.
3. Click **Install** and follow the app. It checks your computer and the headset, backs the headset up, then
   installs.
4. When the app says so, unplug the headset and put it on.

**Upgrade** installs a newer release and keeps your data. **Restore to stock** brings the stock system back from
the backup.

## If something goes wrong

The app says what state the headset is in and what to do next; starting it again goes on where it stopped. To
report a problem, click **Save logs** on PICO Neo 3's page in the app and attach the file to
[an issue](https://github.com/overpressure/falconcv3/issues/new/choose); it leaves out your headset's serial
numbers.

Questions and quick help: the [PICO Neo 3 room](https://matrix.to/#/#overpressure-falconcv3:matrix.org) and the
[Help room](https://matrix.to/#/#overpressure-help:matrix.org) of the project's Matrix space.

## For developers

How it works, how it is built and how it is tested: [docs/](docs/), starting with
[AGENTS.md](AGENTS.md) and [docs/develop/releasing.md](docs/develop/releasing.md).
