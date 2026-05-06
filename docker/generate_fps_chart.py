#!/usr/bin/env python3
"""
Generate FPS charts from FrameView GPU performance data.
Converts MsBetweenPresents to FPS and plots over time.

Input:
    CSV data from STDIN with columns: TimeInSeconds, MsBetweenPresents, Application

Output:
    PNG chart image written to STDOUT

Usage:
    cat data.csv | python3 generate_fps_chart.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import sys
from io import StringIO, BytesIO

def generate_chart_from_stdin():
    """Generate an FPS chart from CSV data on STDIN."""
    
    try:
        # Read CSV from STDIN
        csv_data = sys.stdin.read()
        df = pd.read_csv(StringIO(csv_data))
        
        # Validate required columns
        required_cols = ['TimeInSeconds', 'MsBetweenPresents', 'Application']
        missing = [col for col in required_cols if col not in df.columns]
        if missing:
            sys.stderr.write(f"Error: Missing required columns: {', '.join(missing)}\n")
            sys.exit(1)
        
        # Convert MsBetweenPresents to FPS efficiently: FPS = 1000 / MsBetweenPresents
        df = df.assign(FPS=1000 / df['MsBetweenPresents'])
        
        # Get the application name from the first row
        app_name = df['Application'].iloc[0].lower().replace('.exe', '')
        
        # Create the chart
        plt.figure(figsize=(12, 6))
        plt.plot(df['TimeInSeconds'], df['FPS'], linewidth=1.5, color='#1f77b4')
        
        plt.title(f'{app_name.upper()}: GPU Performance - FPS over Time', 
                  fontsize=14, fontweight='bold')
        plt.xlabel('Time (seconds)', fontsize=12)
        plt.ylabel('FPS', fontsize=12)
        plt.grid(True, alpha=0.3)
        
        # Add some statistics to the plot
        avg_fps = df['FPS'].mean()
        min_fps = df['FPS'].min()
        max_fps = df['FPS'].max()
        
        stats_text = f'Avg FPS: {avg_fps:.1f}\nMin FPS: {min_fps:.1f}\nMax FPS: {max_fps:.1f}'
        plt.text(0.02, 0.98, stats_text, transform=plt.gca().transAxes, 
                 fontsize=10, verticalalignment='top',
                 bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.tight_layout()
        
        # Save the chart to BytesIO and write to STDOUT
        img_buffer = BytesIO()
        plt.savefig(img_buffer, format='png', dpi=150)
        plt.close()
        
        # Write binary PNG data to stdout
        sys.stdout.buffer.write(img_buffer.getvalue())
        
        # Write stats to stderr for user visibility
        sys.stderr.write(f"Chart generated successfully for {app_name}\n")
        sys.stderr.write(f"Average FPS: {avg_fps:.2f}\n")
        sys.stderr.write(f"Min FPS: {min_fps:.2f}\n")
        sys.stderr.write(f"Max FPS: {max_fps:.2f}\n")
        sys.stderr.write(f"Total frames: {len(df)}\n")
        sys.stderr.write(f"Duration: {df['TimeInSeconds'].min():.2f}s - {df['TimeInSeconds'].max():.2f}s\n")
        
        return True
    
    except Exception as e:
        sys.stderr.write(f"Error: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    generate_chart_from_stdin()
