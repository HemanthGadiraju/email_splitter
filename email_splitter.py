# Ask the user to type their email (spaces will be removed from the ends)
email = input("Enter Your Email: ").strip()

# Get everything before the '@' symbol as the username
username = email[:email.index('@')]

# Get everything after the '@' symbol as the domain
domain = email[email.index('@') + 1:]

# Show the extracted username and domain
print(f"Your username is {username} & domain is {domain}")
