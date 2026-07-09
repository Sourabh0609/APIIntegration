# API Integration & JSON Handling

## Project Overview

This project demonstrates how Python communicates with external REST APIs using the `requests` library. It fetches user data from a public API, parses JSON responses, allows users to search for records, and handles API-related errors gracefully.

## Objectives

- Fetch data from an external API
- Parse JSON responses
- Apply search/filter logic
- Handle API errors using exception handling

## Technologies Used

- Python 3
- Requests Library
- JSON
- REST API

## Project Structure

```
APIIntegration/
│── api_integration.py
└── README.md
```

## API Used

**JSONPlaceholder**

https://jsonplaceholder.typicode.com/users

This is a free public API used for testing and learning REST API integration.

## Features

- Fetch user data using HTTP GET requests
- Display user details
- Search users by name
- Handle connection, timeout, and HTTP errors
- Clean and readable output

## How to Run

### 1. Install the Requests library

```bash
pip install requests
```

### 2. Run the project

```bash
python api_integration.py
```

## Sample Output

```
Users from API
----------------------------------------
ID: 1
Name: Leanne Graham
Email: Sincere@april.biz
City: Gwenborough
----------------------------------------

Enter a name to search:
Leanne

User Found
Name : Leanne Graham
Email: Sincere@april.biz
Company: Romaguera-Crona
```

## Learning Outcomes

- Working with REST APIs
- JSON parsing in Python
- Exception handling
- Searching and filtering data
- Using third-party Python libraries

## Author

**Sourabh Rathore**

B.Tech Artificial Intelligence & Machine Learning
IPS Academy, Indore
