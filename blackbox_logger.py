import sys
import os
import platform
import time
import json
from collections import deque
import psutil

class AdvancedBlackBoxLogger:
    def __init__(self, buffer_size=10):
        self.ring_buffer = deque(maxlen=buffer_size)
        
    def log(self, message):
        """Adds a log message with a timestamp to our circular buffer."""
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        formatted_message = f"[{timestamp}] {message}"
        self.ring_buffer.append(formatted_message)
        print(f"Log captured: {message}")

    def capture_system_context(self):
        """Gathers dynamic system hardware metrics right at the moment of the crash."""
        vm = psutil.virtual_memory()
        process = psutil.Process(os.getpid())
        
        return {
            "os": platform.system(),
            "os_release": platform.release(),
            "pid": os.getpid(),
            "timestamp": time.time(),
            "hardware_health": {
                "cpu_usage_percent": psutil.cpu_percent(interval=None),
                "system_memory_percent_used": vm.percent,
                "process_memory_mb_used": round(process.memory_info().rss / (1024 * 1024), 2)
            }
        }

    def dump_crash_report(self, exception_type, exception_value, traceback_obj):
        """Triggered on crash. Writes buffer, live system health, and auto-prints to console."""
        print("\n💥 CRASH DETECTED! Pulling hardware diagnostics and logs...")
        
        crash_data = {
            "crash_reason": f"{exception_type.__name__}: {exception_value}",
            "system_context": self.capture_system_context(),
            "last_logs_before_crash": list(self.ring_buffer)
        }
        
        report_filename = "crash_report.json"
        with open(report_filename, "w") as f:
            json.dump(crash_data, f, indent=4)
            
        print(f"💾 Advanced crash report successfully saved to '{report_filename}'!")
        
        print("\n=== 📂 BLACK-BOX CRASH REPORT DATA ===")
        print(json.dumps(crash_data, indent=4))
        print("=======================================\n")

# Global initialization helper function
def start_black_box(buffer_size=10):
    """Call this function at the entry point of any application to register the black box."""
    logger = AdvancedBlackBoxLogger(buffer_size=buffer_size)
    
    def crash_handler(ex_type, ex_value, ex_traceback):
        logger.dump_crash_report(ex_type, ex_value, ex_traceback)
        sys.__excepthook__(ex_type, ex_value, ex_traceback)
        
    sys.excepthook = crash_handler
    return logger


# --- TEST AND DIAGNOSTIC MODE ---
# This block only runs if you run this file directly. 
# It won't run if you import it into another script!
if __name__ == "__main__":
    print("Starting system monitoring application in diagnostic mode...")
    
    # Start the engine
    app_logger = start_black_box(buffer_size=5)
    
    app_logger.log("Booting system nodes...")
    app_logger.log("Allocating memory spaces...")
    app_logger.log("Processing heavy payload background data...")
    app_logger.log("Unexpected null device reference encountered.")
    
    # Intentionally trigger a crash to confirm everything binds correctly
    raise RuntimeError("Verification Crash: Framework module compiled successfully.")