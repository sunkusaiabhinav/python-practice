
# # import threading
# # import time

# # def task1():
# #     print("Downloading file...")
# #     time.sleep(3)
# #     print("File downloaded")

# # def task2():
# #     print("Sending email...")
# #     time.sleep(2)
# #     print("Email sent")

# # def task3():
# #     print("Calling API...")
# #     time.sleep(4)
# #     print("API response received")

# # t1 = threading.Thread(target=task1)
# # t2 = threading.Thread(target=task2)
# # t3 = threading.Thread(target=task3)

# # t1.start()
# # t2.start()
# # t3.start()

# # t1.join()
# # t2.join()
# # t3.join()

# # print("All tasks completed")





# import threading
# import time

# def download_file(filename, duration):
#     print(f"Downloading {filename}...")

#     time.sleep(duration)

#     print(f"{filename} downloaded successfully!")

# # Create threads
# t1 = threading.Thread(
#     target=download_file,
#     args=("file1.pdf", 3)
# )

# t2 = threading.Thread(
#     target=download_file,
#     args=("file2.jpg", 2)
# )

# t3 = threading.Thread(
#     target=download_file,
#     args=("file3.zip", 4)
# )

# # Start threads
# t1.start()
# t2.start()
# t3.start()

# # Wait for completion
# t1.join()
# t2.join()
# t3.join()

# print("All downloads completed!")



import threading
import time

def send_email(email):
    print(f"Sending email to {email}")

    time.sleep(2)

    print(f"Email sent successfully to {email}")


emails = [
    "user1@gmail.com",
    "user2@gmail.com",
    "user3@gmail.com",
    "user4@gmail.com",
    "user5@gmail.com"
]

threads = []

for email in emails:

    t = threading.Thread(
        target=send_email,
        args=(email,)
    )

    threads.append(t)

    t.start()


for t in threads:
    t.join()

print("All emails sent!")
