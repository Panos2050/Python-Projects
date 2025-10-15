import traceback
import os

log_file = "error_log.txt"
max_errors = 10

# Count how many error tracebacks are already in the file
def get_error_count(file_path):
    if not os.path.exists(file_path):
        return 0
    with open(file_path, "r") as f:
        return f.read().count("Traceback")

try:
    raise Exception("THIS IS THE ERROR MESSAGE.")
except:
    # Get current error count
    error_count = get_error_count(log_file)

    # If too many errors, clear the file
    if error_count >= max_errors:
        open(log_file, "w").close()

    # Append the new error
    with open(log_file, "a") as errorfile:
        errorfile.write(traceback.format_exc())
        errorfile.write("\n" + "-"*40 + "\n")

    print("The traceback info was written to error_log.txt")
