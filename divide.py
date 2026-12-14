import subprocess

API_KEY = "my-secret-api-key"

def get_user(username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    return query

def run_command(command):
    subprocess.run(command, shell=True)

def divide(a, b):
    return a / b
