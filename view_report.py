import json
import os

def analyze_latest_crash():
    report_file = "crash_report.json"
    
    if not os.path.exists(report_file):
        print(f"❌ Error: No crash report found at '{report_file}'. Run your app first!")
        return

    # Read the JSON black-box file
    with open(report_file, "r") as f:
        data = json.load(f)
        
    system = data.get("system_context", {})
    metrics = system.get("hardware_health", {})
    logs = data.get("last_logs_before_crash", [])

    print("\n" + "="*50)
    print("       🚨 BLACK-BOX CRASH LOG INTELLIGENCE 🚨       ")
    print("="*50)
    
    # 1. Print Core Crash Information
    print(f"💥 CRASH REASON : {data.get('crash_reason')}")
    print(f"🖥️ SYSTEM OS    : {system.get('os')} ({system.get('os_release')})")
    print(f"🆔 PROCESS ID   : {system.get('pid')}")
    print("-"*50)
    
    # 2. Analyze and Flag Hardware Health Diagnostics
    print("📊 HARDWARE HEALTH AT MOMENT OF CRASH:")
    cpu = metrics.get("cpu_usage_percent", 0)
    ram = metrics.get("system_memory_percent_used", 0)
    proc_ram = metrics.get("process_memory_mb_used", 0)
    
    print(f"  • CPU Usage    : {cpu}%")
    print(f"  • System RAM   : {ram}% used")
    print(f"  • App RAM Footprint : {proc_ram} MB")
    
    # System Resource Alerts
    if cpu > 80:
        print("  ⚠️ ALERT: High CPU utilization detected! Potential infinite loop.")
    if ram > 90:
        print("  ⚠️ ALERT: System was critically low on memory!")
    if cpu <= 80 and ram <= 90:
        print("  ✅ DIAGNOSTIC: Hardware health was within safe operational parameters.")
        
    print("-"*50)
    
    # 3. Print Event History Timeline
    print("⏳ LAST EVENTS RECORDED BEFORE SYSTEM FAILURE:")
    for idx, log_entry in enumerate(logs, 1):
        print(f"  {idx}. {log_entry}")
        
    print("="*50 + "\n")

if __name__ == "__main__":
    analyze_latest_crash()