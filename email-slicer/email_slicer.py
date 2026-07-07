"""
Takes an email address and pulls it apart into its three pieces:
the name before the @, the domain, and the top-level extension after the dot.
A small exercise in string splitting and input validation.
"""


def slice_email(email):
    email = email.strip().lower()
    if "@" not in email or email.count("@") != 1:
        raise ValueError("Invalid email address")

    username, domain = email.split("@")
    if not username or "." not in domain:
        raise ValueError("Invalid email address")

    domain_name, _, extension = domain.rpartition(".")
    return {"username": username, "domain": domain_name, "extension": extension}


if __name__ == "__main__":
    try:
        parts = slice_email(input("Enter an email address: "))
        print(f"Username : {parts['username']}")
        print(f"Domain   : {parts['domain']}")
        print(f"Extension: .{parts['extension']}")
    except ValueError as error:
        print(f"Error: {error}")
