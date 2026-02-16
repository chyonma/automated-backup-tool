# Automated Backup Tool

A small Python project I built to automatically create daily backups of a folder.
Nothing fancy — just a clean, practical CLI tool that actually does something useful.

## What this tool does

* Takes source and destination paths from the command line
* Creates backups automatically at a scheduled time
* Makes a new timestamped folder every run (so nothing gets overwritten)
* Handles invalid paths and exits cleanly

## Built With

* Python
* argparse (for CLI input)
* schedule (for automation)
* shutil & os (file handling)

## How to run

Install dependency first:
pip install schedule

Then run:
python backup_tool.py --source "SOURCE_PATH" --dest "DESTINATION_PATH"

Example:
python backup_tool.py --source "C:\Users\YourName\Pictures\Screenshots" --dest "D:\Backups"

## How it behaves

When you start the script, it waits for the scheduled time and performs a backup automatically.
Each backup is stored inside a folder named with date and time, so older backups stay safe.

## Stop the program

Press **Ctrl + C** anytime to stop the scheduler.

## Why I made this

This was part of my Python wrap-up phase — the goal was to build something small but practical instead of just following tutorials.
Feel free to explore, modify, or use this however you like. Happy coding!
