# Tarkov-Low-Pop-Server-Finder

This is a simple command-line tool that uses time zones to help you find low population servers in the game Escape From Tarkov.

By calculating the local time of various server regions, the script identifies servers where it is currently nighttime (between 1:00 AM and 8:00 AM local time), increasing the chances of finding low population or "dead" raids.

## Requirements

The script uses Python's built-in `zoneinfo` library, which requires the `tzdata` package on Windows.
You can install the required dependencies using:
```bash
pip install -r requirements.txt
```
## Usage

You must have Python 3 installed on your system.

Run the script from your terminal:

```bash
python ServerFinder.py
```

### Options:
1. **All servers + local time**: Lists all available EFT server regions, their current local time, and tags the low population ones.
2. **LOW POP servers only**: Filters the list to display only the servers that currently have a low population.
3. **Quit**: Exits the program.

## Note
The tool is still a work in progress.
