# # Task1 - Check status of the service (hardcoded service name) every 2 seconds.
# # If the service is down, print "Service is down!" else print "Service is up!"

# serviceName = "BITS"

# import time
# import subprocess

# while True:
#     result = subprocess.run(
#         ["sc", "query", serviceName],
#         capture_output=True,
#         text=True
#     )
#     print(f"Service status for {serviceName} is {result.stdout}")

#     if "RUNNING" in result.stdout:
#         print("Service is up")      
#     else:
#         print("Service is down")
#     time.sleep(2)


# Task2 - Use function for above task to pass service name as parameter and check status of the service and start monitoring.

def serviceStatus(serviceName):
    import subprocess
    result = subprocess.run(
        ["sc", "query", serviceName],
        capture_output=True,
        text=True
    )
    print(f"Service status for {serviceName} is {result.stdout}")

serviceStatus("BITS")        