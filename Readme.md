# Random Link Opener

A Python script that opens random links from a CSV file while keeping track of visited links to avoid repetition.

## Overview

This script is designed to help you explore a collection of links systematically. It reads links from a CSV file (which can be exported from Moodle or other platforms), randomly selects an unvisited link, opens it in your system's default browser, and records it in a visited links file to prevent duplicate visits.

## Features

- **Random Selection**: Opens a random unvisited link from your CSV file
- **Visit Tracking**: Automatically tracks which links have been opened in `visited.txt`
- **Progress Display**: Shows how many links you've visited out of the total
- **No Duplicates**: Ensures you never visit the same link twice
- **Previous Link Access**: Re-open the last visited link with a single command
- **Reset Capability**: Clear visited history to start over
- **Flexible Input**: Works with CSV files from Moodle exports or manually created files

## Requirements

- Python 3.x
- Standard library modules (csv, random, webbrowser, os, argparse)

No additional package installation required!

## Setup

1. Create a CSV file named `links.csv` (or any name of your choice) containing your links
2. Place the file in the same directory as `random_generator.py`

### CSV File Format

The CSV file should contain links, either:

- One link per row
- Multiple links per row, separated by commas
- Links can have trailing commas

**Example** (`links.csv`):

```csv
https://www.example.com,
https://www.example2.com,
https://www.example3.com,
```

Or copy-paste directly from Moodle or other sources into a CSV file.

## Usage

### Basic Usage

Open a random unvisited link from `links.csv`:

```bash
python random_generator.py
```

### Specify a Different CSV File

Use a custom CSV file:

```bash
python random_generator.py my_links.csv
```

### Open the Previous Link

Re-open the last visited link:

```bash
python random_generator.py --previous
```

or

```bash
python random_generator.py -p
```

### Clear Visited History

Start fresh by clearing the visited links file:

```bash
python random_generator.py --clear
```

or

```bash
python random_generator.py -c
```

This will remove all records from `visited.txt` and then open a random link.

## How It Works

1. **Load Links**: The script reads all links from the specified CSV file
2. **Check History**: It loads previously visited links from `visited.txt`
3. **Filter**: Removes already-visited links from the pool
4. **Random Selection**: Picks a random link from the remaining unvisited links
5. **Open & Record**: Opens the link in your default browser and saves it to `visited.txt`
6. **Progress**: Displays how many links you've visited out of the total

## Files

- **`random_generator.py`**: Main script
- **`links.csv`**: Input file containing your links (default name)
- **`visited.txt`**: Automatically created/updated file tracking visited links

## Example Session

```bash
$ python random_generator.py
Opening: https://www.example.com
Progress: 1/10 links visited
Link saved to visited.txt

$ python random_generator.py
Opening: https://www.example3.com
Progress: 2/10 links visited
Link saved to visited.txt

# After visiting all links:
$ python random_generator.py
All links have been visited!
Total links: 10, Visited: 10

# Start over:
$ python random_generator.py --clear
Cleared visited.txt
Opening: https://www.example2.com
Progress: 1/10 links visited
Link saved to visited.txt
```

## Tips

- **Exporting from Moodle**: Export your Moodle links as CSV and use directly with this script
- **Manual Creation**: Simply create a text file with links, save as `.csv`
- **Backup**: Keep a backup of your `links.csv` file
- **Reset Anytime**: Use `--clear` to start your link exploration from the beginning

## Command Line Options

| Option       | Short | Description                                    |
| ------------ | ----- | ---------------------------------------------- |
| `file`       | -     | CSV file path (optional, default: `links.csv`) |
| `--previous` | `-p`  | Open the last visited link                     |
| `--clear`    | `-c`  | Clear visited history before running           |

## License

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
