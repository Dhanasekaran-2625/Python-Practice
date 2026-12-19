
import threading
import time

# Function 1
def studying():
    for i in range(3):
        print("Studying...")
        time.sleep(1)

# Function 2
def exercising():
    for i in range(3):
        print("Exercising...")
        time.sleep(1)

# Function 3
def playing():
    for i in range(3):
        print("Playing...")
        time.sleep(1)

# Create three threads
t1 = threading.Thread(target=studying)
t2 = threading.Thread(target=exercising)
t3 = threading.Thread(target=playing)

# Start three threads
t1.start()
t2.start()
t3.start()

#  threads to complete
t1.join()
t2.join()
t3.join()

print("All tasks completed!")
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------



import threading
import time

# Download function
def download_file(filename):
    print(filename, "Downloading started...")

    time.sleep(3)

    print(filename, "Downloaded successfully!")

# Create three threads
t1 = threading.Thread(target=download_file, args=("File1.pdf",))
t2 = threading.Thread(target=download_file, args=("File2.jpg",))
t3 = threading.Thread(target=download_file, args=("File3.xlsx",))

# Start downloading
t1.start()
t2.start()
t3.start()

# downloads to complete
t1.join()
t2.join()
t3.join()

print("All downloads completed!")
