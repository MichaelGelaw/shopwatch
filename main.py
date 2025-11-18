import time
from run_watch import run_watch

def main():
    for i in range(3):  # run 3 times for demonstration
        run_watch()
        time.sleep(60)  # wait 1 minute before next run

if __name__ == "__main__":
    main()