import os
# name = ''
# try:
#  while name != "your name":
#     print("Please type your name")
#     name = input('>')

# finally:
#    print("Thnx!")

# while True:
#     print("Please enter your name.")
#     name = input('>')
#     if name == "your name" :
#         break
# print("Thank you!")

while True:
    print("Who are you?")
    name = input(">")
    if name != "Ram":
      continue
    print("hello Ram. What's the password? {It is a vulture}")
    password = input('>')
    if password == os.environ.get("ABSWP_PASSWORD", "Jatayu"):
       break
print("ACCESS GRANTED!")