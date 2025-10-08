# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 10:02:10 2025

@author: student
"""

import threading
import time
from datetime import datetime

# Function for threads to print table of 2
def print_table(thread_id):
    for i in range(1, 11):
        result = 2 * i
        print(f"Thread-{thread_id}: 2 x {i} = {result}")
        time.sleep(0.5)  # Sleep to allow other threads to run
    
    # Print completion timestamp
    print(f"✅ Thread-{thread_id} completed at {datetime.now().strftime('%H:%M:%S')}")

# Create 3 threads
t1 = threading.Thread(target=print_table, args=(1,))
t2 = threading.Thread(target=print_table, args=(2,))
t3 = threading.Thread(target=print_table, args=(3,))

# Start the threads
t1.start()
t2.start()
t3.start()

# Wait for all threads to finish
t1.join()
t2.join()
t3.join()

print("All threads finished.")
