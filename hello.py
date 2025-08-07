from flask import Flask

# Create a Flask application
app = Flask(__name__)

# Define a route for the homepage
@app.route("/")
def home():
    return "Hello, Flask! 🚀"

# Define a route with a dynamic URL
@app.route("/user/<username>")
def greet_user(username):
    return f"Hello, {username}! 👋"

# Run the app if executed directly
if __name__ == "__main__":
    app.run(debug=False,host='0.0.0.0', port=5000)  # Debug mode for development
