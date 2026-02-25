# SysInfo CLI

A lightweight Linux CLI tool to display system information.

## Features

- OS information (name, version, kernel)
- CPU details (model, cores, load average)
- Memory usage statistics
- Disk usage for root partition
- GPU information
- Network interfaces and IPs
- Logged in users
- System uptime

## Requirements

- Python 3.6+
- Linux operating system

## Installation

### Option 1: Install with pip

```bash
cd sysinfo-cli
pip install .
```

Then run:
```bash
sysinfo
```

### Option 2: Run directly

```bash
chmod +x sysinfo.py
./sysinfo.py
```

Or:
```bash
python3 sysinfo.py
```

## Usage

Simply run the command:

```bash
sysinfo
```

Output example:
```
==================================================
       LINUX SYSTEM INFORMATION
==================================================
  Generated: 2026-02-25 10:51:59

==================================================
  SYSTEM
==================================================
  Hostname            : my-machine
  OS                  : Ubuntu 22.04.3 LTS
  Version             : 22.04.3 LTS (Jammy Jellyfish)
  Kernel              : 5.15.0-91-generic
  Architecture        : x86_64
  Uptime              : 3 days, 14 hours, 22 minutes

==================================================
  CPU
==================================================
  Model               : Intel(R) Core(TM) i7-10700K CPU @ 3.80GHz
  Cores               : 16
  Load Average        : 0.25, 0.18, 0.15
...
```

## Uninstall

```bash
pip uninstall sysinfo
```

## License

MIT License