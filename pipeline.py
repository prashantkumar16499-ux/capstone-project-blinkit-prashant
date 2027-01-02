import subprocess

def run_pipeline():
    try:
        print("Running clean.py...")
        subprocess.run(["python3", "clean.py"], check=True)
        print("Data cleaning complete!")
        print("Pipeline executed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error occurred during pipeline execution: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    run_pipeline()
