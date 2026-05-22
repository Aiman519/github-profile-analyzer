# ANSWERS

## 1. How to Run

Requirements:
 Python 3 installed

Steps:

1. Clone the repository  
2. Open terminal inside the project folder  
3. Install dependencies:

pip install -r requirements.txt

4. Run the application:

python app.py

---

## 2. Stack Choice

I used Python for this project because it is simple and quick to work with, especially for API-based tasks. It also has good support for making HTTP requests using the requests library.

I also used the rich library to make the terminal output look cleaner and easier to read.

A worse choice for this project would have been something like Java Spring Boot because it would require a lot more setup and boilerplate code for a relatively small API consumer project like this.

---

## 3. One Real Edge Case

Edge Case: Empty username input

File: app.py

The application checks if the username is empty before making any API call.

If this was not handled, the program would still try to call the GitHub API with an invalid request, which could lead to errors or unnecessary API calls.

---

## 4. AI Usage

I used ChatGPT to:
 Understand the project requirements clearly  
 Help structure the initial version of the Python project  
 Get help for writing the code, I mentioned the errors and the requirements that i needed
 Improve error handling and edge case handling  

 

One thing I changed:
The original AI-generated version did not sort repositories by stars. I updated the code to sort repositories so that the top repositories are shown first, which makes the output more useful.

---

## 5. Honest Gap

One thing that is still missing in this project is automated testing.

If I had more time, I would:
Add unit tests for the main functions  
Add caching to reduce repeated API calls  
Add a feature to compare two GitHub users side by side  