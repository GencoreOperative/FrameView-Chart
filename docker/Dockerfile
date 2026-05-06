FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    libfreetype6 \
    libpng16-16 \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip install --no-cache-dir pandas matplotlib

# Copy the chart generation script
COPY generate_fps_chart.py /app/generate_fps_chart.py

# Make it executable
RUN chmod +x /app/generate_fps_chart.py

# Set the entry point
ENTRYPOINT ["/app/generate_fps_chart.py"]
