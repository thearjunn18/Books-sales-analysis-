# Amazon Top 50 Bestselling Books – Data Analysis

## About the Project

This is one of my first data analysis projects as a first-year B.Tech IT student.

In this project, I worked with an Amazon Top 50 bestselling books dataset to explore different patterns in book ratings, reviews, prices, authors, and genres.

My main aim was to practice Python and learn how data can be explored, analysed, and presented using visualisations.

I also created a simple interactive dashboard using Streamlit so that the analysis can be explored more easily.

## Dataset

The dataset contains information about Amazon's Top 50 bestselling books from 2009 to 2019.

Some of the columns included are:

- **Name:** Name of the book
- **Author:** Author of the book
- **User Rating:** Average user rating
- **Reviews:** Number of reviews
- **Price:** Book price
- **Year:** Year of the record
- **Genre:** Fiction or Non-Fiction

## What I Explored

During this project, I tried to answer questions like:

- Which books appeared in the Top 50 list most frequently?
- Which authors appeared most often?
- How do Fiction and Non-Fiction books compare?
- How have book ratings changed over the years?
- Is there any relationship between user ratings and the number of reviews?
- How do book prices vary?
- Which genres had more entries in different years?

## Tools and Technologies

- **Python** – Main programming language
- **Pandas** – Data cleaning and analysis
- **Matplotlib / Seaborn** – Data visualisation in the notebook
- **Plotly** – Interactive charts
- **Streamlit** – Building the dashboard
- **Jupyter Notebook** – Performing exploratory data analysis
- **Git & GitHub** – Managing and sharing the project

## Project Structure

```text
Amazon-Book-Analytics/
│
├── app.py                  # Streamlit dashboard
├── mainBook.ipynb          # Data analysis notebook
├── Bookseller.csv          # Dataset
├── requirements.txt        # Required Python libraries
└── README.md               # Project documentation
```

## How to Run the Project Locally

If you want to run this project on your system, follow these steps:

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/amazon-book-analytics.git
```

**2. Open the project folder**

```bash
cd amazon-book-analytics
```

**3. Create a virtual environment**

```bash
python3 -m venv .venv
```

**4. Activate the environment**

For macOS / Linux:

```bash
source .venv/bin/activate
```

**5. Install the required libraries**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit app**

```bash
https://amazon-book-analytics.streamlit.app/
```

The dashboard should open in your browser.

## What I Learned

While working on this project, I got practical experience with:

- Working with a real-world dataset.
- Understanding and analysing data using Pandas.
- Using grouping and aggregation to find patterns.
- Creating different types of charts and visualisations.
- Understanding relationships between different columns.
- Building a basic interactive dashboard using Streamlit.
- Organising a project and uploading it to GitHub.

## Limitations

This dataset contains information about books appearing in the Top 50 list. It does not contain actual Amazon sales figures.

Therefore, the analysis is based on ratings, reviews, prices, and appearances in the list, rather than actual sales performance.

## Live Dashboard

You can explore the interactive dashboard here:

**[Add your Streamlit Cloud link here]**

---

This is an ongoing learning project, and I hope to improve it as I learn more about data analysis and Python.

Thanks for checking it out!
