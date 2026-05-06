# FrameView FPS Chart Generator

A containerized tool for generating GPU performance charts from FrameView CSV exports. Converts frame timing data into beautiful, publication-ready FPS graphs.

## Features

- **Containerized**: Docker-based, no local dependencies beyond Docker
- **Simple wrapper script**: Easy-to-use CLI for quick chart generation
- **Advanced STDIN/STDOUT Interface**: Pipe CSV data directly for scripting and automation
- **Statistics Overlay**: Displays average, min, and max FPS directly on the chart
- **High Quality**: 150 DPI PNG output suitable for presentations and reports

## Installation

### Standard Installation

1. Build the Docker image:
```bash
make build
```

2. (Optional) Place the `frameview-chart` script in your PATH for system-wide access:
```bash
# Option 1: Copy to a PATH directory
sudo cp frameview-chart /usr/local/bin/frameview-chart
chmod +x /usr/local/bin/frameview-chart

# Option 2: Create a symlink
sudo ln -s "$(pwd)/frameview-chart" /usr/local/bin/frameview-chart
```

3. Verify Docker is installed and running:
```bash
docker --version
```

### Minimal Installation

If you only need Docker-based piping (no wrapper script):

```bash
make build
docker --version
```

You can then use `docker run --rm -i frameview-chart` directly.

## Usage

### Quick Start: Using the frameview-chart Script

The simplest way to use the tool is with the `frameview-chart` wrapper script:

```bash
frameview-chart FrameView_eldenring.exe_2026_05_04T193948_Log.csv
```

This generates a chart file automatically named based on the application in your CSV (e.g., `eldenring_fps_chart.png`).

**Interactive mode** - if you don't provide a file path:
```bash
frameview-chart
# Prompts: Enter path to FrameView CSV export: <type path>
```

The wrapper script handles:
- Automatic output filename generation
- Overwrite confirmation
- Permission validation
- Platform compatibility (no folder mounting needed)

### Advanced: Direct Docker Usage with Piping

For advanced use cases, you can invoke Docker directly with STDIN/STDOUT. This approach avoids folder mounting entirely, making it ideal for scripting and systems like macOS with restricted permissions:

```bash
# Pipe CSV to Docker, capture PNG output
cat FrameView_export.csv | docker run --rm -i frameview-chart > output.png
```

**Why STDIN/STDOUT?** 
- No need to mount volumes into Docker
- Avoids permission issues on macOS and restricted systems
- Perfect for pipelines and scripting
- Works seamlessly with remote or cloud systems

**Examples with pipelines:**

```bash
# Process multiple CSVs in a loop
for csv in *.csv; do
  cat "$csv" | docker run --rm -i frameview-chart > "${csv%.csv}.png"
done

# Compress output on the fly
cat data.csv | docker run --rm -i frameview-chart | gzip > chart.png.gz

# Process and view immediately
cat data.csv | docker run --rm -i frameview-chart > chart.png && xdg-open chart.png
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

### Understanding the Architecture

This tool uses a layered approach:

1. **`frameview-chart` script** - Simple wrapper for everyday use
   - Handles file I/O, validation, and user prompts
   - Generates output filenames automatically
   - No Docker knowledge required

2. **Docker image** - Runs the core Python script
   - Accepts STDIN and writes to STDOUT
   - Can be invoked directly for advanced use cases
   - Lightweight (~200MB)

### Building the Image with Makefile

Use the provided Makefile to build the Docker image:

```bash
make build          # Build the Docker image
make clean          # Remove the Docker image
make help           # Show available commands
```

### Manual Docker Execution (Advanced)

For direct Docker invocation with STDIN/STDOUT:

```bash
cat data.csv | docker run --rm -i frameview-chart > output.png
```

The `-i` flag allows the container to read from stdin. Output is written to stdout as binary PNG data.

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

**Using the frameview-chart script:**
```bash
$ frameview-chart bad.csv
Error: Missing required columns: TimeInSeconds, MsBetweenPresents

$ frameview-chart missing_file.csv
Error: File not found: missing_file.csv

$ frameview-chart data.csv
✓ Chart saved to eldenring_fps_chart.png (245K)
```

**Using Docker directly:**
```bash
$ cat bad.csv | docker run --rm -i frameview-chart 2>&1
Error: Missing required columns: TimeInSeconds, MsBetweenPresents

$ cat data.csv | docker run --rm -i frameview-chart > chart.png 2>&1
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
