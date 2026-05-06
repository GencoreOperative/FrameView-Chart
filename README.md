# FrameView FPS Chart Generator

A containerized tool for generating GPU performance charts from FrameView CSV exports. Converts frame timing data into beautiful, publication-ready FPS graphs.

## Features

- **STDIN/STDOUT Interface**: Pipe CSV data directly; output PNG to stdout
- **Containerized**: Docker-based, no local dependencies beyond Docker
- **Zero Configuration**: Automatic image building on first run
- **Statistics Overlay**: Displays average, min, and max FPS directly on the chart
- **High Quality**: 150 DPI PNG output suitable for presentations and reports

## Installation

1. Build the Docker image:
```bash
make build
```

2. Place the `frameview-chart` script in your PATH (optional):
```bash
# Option 1: Copy to a PATH directory
sudo cp frameview-chart /usr/local/bin/frameview-chart
chmod +x /usr/local/bin/frameview-chart

# Option 2: Create a symlink
sudo ln -s "$(pwd)/frameview-chart" /usr/local/bin/frameview-chart
```

3. Ensure Docker is installed and running:
```bash
docker --version
```

## Usage

### Basic Usage

Generate a chart from a FrameView CSV export:

```bash
cat FrameView_eldenring.exe_2026_05_04T193948_Log.csv | frameview-chart > fps_chart.png
```

### With Input Redirection

```bash
frameview-chart < FrameView_export.csv > output.png
```

### In a Pipeline

```bash
# Compress the output on the fly
cat data.csv | frameview-chart | gzip > chart.png.gz

# Generate chart and immediately view it
cat data.csv | frameview-chart > chart.png && xdg-open chart.png
```

## CSV Format

The input CSV must contain the following columns:

| Column Name | Description |
|---|---|
| `TimeInSeconds` | Frame timestamp in seconds (float) |
| `MsBetweenPresents` | Time between frames in milliseconds |
| `Application` | Application name/path |

### Example CSV Structure

```csv
Application,TimeInSeconds,MsBetweenPresents,...
eldenring.exe,0.0,16.67,...
eldenring.exe,0.0167,16.72,...
eldenring.exe,0.0334,16.68,...
```

## Output

A PNG image file containing:
- **Line graph** of FPS over time
- **Statistics box** showing:
  - Average FPS
  - Minimum FPS
  - Maximum FPS
- **Labeled axes** with frame timing and FPS values
- **Grid overlay** for easier reading

## Docker Details

### Building the Image with Makefile

Use the provided Makefile to build the Docker image:

```bash
make build          # Build the Docker image
make clean          # Remove the Docker image
make help           # Show available commands
```

The Makefile handles:
- Building the image with proper naming
- Clean removal when needed
- Consistent build configuration

### Manual Docker Execution

You can also use the Docker image directly:

```bash
cat data.csv | docker run --rm -i frameview-chart > output.png
```

### Image Specifications

- **Base Image**: `python:3.11-slim`
- **Size**: ~200MB (minimal, optimized)
- **Entry Point**: Python script reading from STDIN

## Requirements

### System Requirements

- **Docker** (any recent version)
- **~200MB** disk space for the Docker image
- No Python installation required on your system

### Python Dependencies (in Docker)

- `pandas` - CSV parsing and data manipulation
- `matplotlib` - Chart generation

## Error Handling

The tool provides helpful error messages:

```bash
# Missing required columns
$ cat bad.csv | frameview-chart 2>&1
Error: Missing required columns: TimeInSeconds, MsBetweenPresents

# Invalid CSV format
$ echo "invalid" | frameview-chart 2>&1
Error: No columns to parse from file

# Successful generation
$ cat data.csv | frameview-chart 2>&1
Chart generated successfully for eldenring
Average FPS: 142.50
Min FPS: 120.00
Max FPS: 160.00
Total frames: 1200
Duration: 0.00s - 20.01s
```

## Troubleshooting

### Docker image not building

Ensure Docker daemon is running:
```bash
docker ps
```

### Permission denied on frameview-chart

Make the script executable:
```bash
chmod +x frameview-chart
```

### "Cannot connect to Docker daemon"

Start Docker:
```bash
# Linux
sudo systemctl start docker

# macOS
open /Applications/Docker.app
```

## Performance

- **Chart generation time**: 2-5 seconds (depending on CSV size)
- **Input file size**: Tested with files up to 100MB
- **Typical CSV size**: 10-50MB for 1-hour gameplay session

## License

This tool is provided as-is for GPU performance analysis.

## Support

For issues with the chart generator, please check:
1. CSV format matches the required columns
2. CSV values are valid (no missing data)
3. Docker is installed and running
