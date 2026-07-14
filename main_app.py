# Import the black box initialization function from your library file
from blackbox_logger import start_black_box
import time

print("--- [Main App] Launching E-Commerce Simulation ---")

# 1. Start the black box engine (it registers itself automatically to watch for crashes)
logger = start_black_box(buffer_size=5)

# 2. Simulate a normal user journey flow
logger.log("User added Item #402 (Laptop) to cart.")
time.sleep(0.5)
logger.log("User clicked 'Proceed to Checkout'.")
time.sleep(0.5)
logger.log("Contacting payment gateway servers...")

# 3. Simulate a sudden network runtime dependency failure
gateway_status = None 

logger.log("Attempting to read response status code...")
# This line will fail because gateway_status is None (Null)
if gateway_status.get("code") == 200:
    logger.log("Payment successful!")