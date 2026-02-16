import os
import shutil
import datetime
import schedule
import time
import argparse

parser = argparse.ArgumentParser(description="Automated Backup Tool")

parser.add_argument("--source", required=True, help="Source folder path")
parser.add_argument("--dest", required=True, help="Destination folder path")
args = parser.parse_args()
source_dir = args.source
destination_dir = args.dest

if not os.path.exists(source_dir):
    print("Error: Source folder not found.")
    exit()

if not os.path.exists(destination_dir):
    print("Error: Destination folder not found.")
    exit()


def copy_folder_to_directory(source, dest):
    if not os.path.exists(source):
        print("Source folder not found.")
        return

    today = datetime.datetime.today().strftime("%Y-%m-%d-%H-%M")
    dest_dir = os.path.join(dest,today)

    try:
        shutil.copytree(source, dest_dir)
        print(f"Folder copied to {dest_dir}")
    except FileExistsError:
        print(f"Backup skipped: {dest_dir} already exists.")

def run_backup():
    copy_folder_to_directory(source_dir, destination_dir)

    
print("Backup scheduler started... Press Ctrl+C to exit.")
schedule.every().day.at("21:49").do(run_backup)

try:
    while True:
        schedule.run_pending()
        time.sleep(60)       
except KeyboardInterrupt:
    print("\nScheduler stopped by user.")
