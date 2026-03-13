# Python, SQL & Data Analysis Assessment

This repository contains solutions to a multi-part technical assessment covering **Python programming, API interaction, HTML parsing, FastAPI development, data analysis, and SQL querying**. Each task focuses on solving real-world problems using appropriate tools and libraries. 

The objective of this project was not only to complete the tasks but also to **demonstrate clean implementation, proper error handling, and practical use of modern Python libraries**.

---

# Task 1 — Fetching & Analyzing API Data (Python Requests)

### Objective

Fetch data from the API:

```
https://jsonplaceholder.typicode.com/posts
```

and perform simple analytical operations on the retrieved dataset. 

### Solution Approach

We used the following Python libraries:

* **requests** → to fetch API data
* **pandas** → for data manipulation and analysis
* **numpy** → optional support for numerical operations

### Steps Implemented

1. **Fetching Data**

   * Used `requests.get()` to retrieve all posts from the API.
   * Converted the JSON response into a Pandas DataFrame for easier processing.

2. **Printing All Posts**

   * Displayed the fetched posts in structured tabular format using Pandas.

3. **Counting Distinct Users**

   * Extracted unique `userId` values using:

```python
df['userId'].nunique()
```

4. **User With Highest Number of Posts**

   * Used `value_counts()` to identify which `userId` posted the most.

5. **Average Word Length of Post Titles**

   * Tokenized the title column.
   * Computed the average word length across all titles.

### Key Learning

Transforming raw API JSON responses into structured datasets allows quick analytics using Pandas.

---

# Task 2 — HTML Parsing

### Objective

Parse a given HTML document and extract:

1. All `href` links
2. All `class` attributes of `<a>` tags

The task also required implementing a **solution without BeautifulSoup** for additional points. 

---

## Solution 1 — Using BeautifulSoup

### Tools Used

* **BeautifulSoup (bs4)**

### Implementation

1. Parse the HTML string:

```python
soup = BeautifulSoup(html_text, "html.parser")
```

2. Extract all links:

```python
[a['href'] for a in soup.find_all('a')]
```

3. Extract class attributes:

```python
[a.get('class') for a in soup.find_all('a')]
```

---

## Solution 2 — Without BeautifulSoup

To demonstrate deeper understanding of HTML structure, a **manual parser using Python string processing / regex** was implemented.

Steps:

1. Search for `<a>` tags.
2. Extract attributes from the tag.
3. Retrieve values for `href` and `class`.

This approach simulates how a lightweight HTML parser works internally.

---

## Solution 3 — Recursive HTML Parser

An optional recursive approach was implemented to:

* Traverse nested HTML nodes
* Process children tags
* Extract attributes dynamically

This demonstrates understanding of **tree traversal in markup documents**.

---

# Task 3 — FastAPI Service

### Objective

Build two REST API endpoints using **FastAPI**. 

---

## Endpoint 1 — Sum of Two Numbers

### API Behavior

Input:

```
{
  "a": 5,
  "b": 7
}
```

Output:

```
{
  "sum": 12
}
```

### Implementation Details

We used **Pydantic models** for validation.

Key features:

* Ensures only numeric values are accepted
* Returns proper validation errors for invalid input
* Clean separation between request validation and business logic

Example validation logic:

```python
class SumRequest(BaseModel):
    a: float
    b: float
```

FastAPI automatically handles invalid inputs and returns descriptive error responses.

---

## Endpoint 2 — Convert Lowercase to Uppercase

### API Behavior

Input:

```
"hello"
```

Output:

```
"HELLO"
```

### Implementation

A simple endpoint receives a lowercase string and returns its uppercase equivalent using Python’s built-in `.upper()` method.

---

# Task 4 — Retail Data Analysis

### Dataset

Global Electronics Retailer dataset

Download source:

```
https://maven-datasets.s3.amazonaws.com/Global+Electronics+Retailer/Global+Electronics+Retailer.zip
```

The dataset contains information about:

* Orders
* Customers
* Products
* Stores
* Sales performance

---

## Data Processing Approach

### 1. Data Cleaning

Steps included:

* Parsing date columns
* Handling missing values
* Converting numeric fields
* Removing formatting issues

### 2. Dataset Merging

Multiple tables were joined into a single analytical dataset using keys such as:

* `CustomerKey`
* `ProductKey`
* `StoreKey`

This allowed us to perform cross-domain analysis such as **customer demographics vs product sales**.

---

## Exploratory Data Analysis

The following insights were generated:

### Sales Performance

* Revenue and profit by product category
* Top performing products

### Customer Analysis

* Customer age distribution
* Gender distribution
* Customer count by country

### Order Insights

* Average order value by category
* Revenue trends by year
* Customer retention over time

Visualizations were generated using:

* **Matplotlib**
* **Pandas plotting**

The analysis notebook contains all charts and derived insights.

---

# Task 5 — SQL Ranking Problems

The final section focused on solving ranking problems using SQL.

---

## Query A — Second Topper

Return the student with the **second highest marks**.

### Approach

Sort marks in descending order and use:

```
LIMIT / OFFSET
```

or

```
ROW_NUMBER()
```

to identify the second ranked student.

---

## Query B — Ranking With Alphabetical Tie Break

If two students have the same marks:

* Rank by **marks descending**
* Break ties by **name ascending**

### Approach

Use:

```
ROW_NUMBER() OVER (ORDER BY marks DESC, name ASC)
```

Then select the student with rank = 2.

---

## Query C — Shared Ranking (Dense Ranking)

If multiple students share the same marks:

* They receive the same rank.

Example:

```
97 → Rank 1
97 → Rank 1
95 → Rank 2
```

### Approach

Use:

```
DENSE_RANK() OVER (ORDER BY marks DESC)
```

Then filter:

```
WHERE rank = 2
```

---

# Technologies Used

* Python
* Pandas
* NumPy
* Requests
* BeautifulSoup
* FastAPI
* Pydantic
* SQL
* Matplotlib

---

# How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Run FastAPI Server

```bash
uvicorn main:app --reload
```

---

### Run Data Analysis

Open the notebook:

```
task4_data_analysis.ipynb
```

and run all cells.

---

# Key Takeaways

This project demonstrates practical skills in:

* API consumption
* HTML parsing
* REST API development
* Data analysis
* SQL ranking queries
* Clean and structured Python programming

Each task emphasizes selecting the **right tool for the problem while writing maintainable and readable code**.