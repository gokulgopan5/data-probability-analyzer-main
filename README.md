 Data + Probability Analyzer

An interactive **Streamlit web application** for data analysis, statistical insights, probability calculations, and simulations.


 Features

Dataset Upload & Preprocessing

* Upload CSV and Excel files
* Preview dataset (first rows)
* View dataset metadata (rows, columns, data types)
* Handle missing values:

  * Drop rows
  * Fill with mean / median
* Select specific columns for analysis


 Statistics Dashboard

* Summary statistics (mean, median, std, etc.)
* Min, max, and range
* Visualizations:

  * Histogram
  * Box plot
* Categorical analysis:

  * Value counts
  * Bar chart


 Probability Calculator

* Compute basic probability
* AND condition probability
* Conditional probability (P(A|B))
* Works dynamically with uploaded datasets


 Simulation Module

* Coin toss simulation
* Dice roll simulation
* Adjustable number of trials
* Displays frequency distributions

 Tech Stack

* **Python**
* **Streamlit**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Seaborn**

 Project Structure

DataAnalyzerApp/
│
├── app.py              # Main Streamlit app
├── requirements.txt   # Dependencies
└── README.md          # Project documentation

 How to Run Locally

1️1) Clone the repository

git clone https://github.com/yourusername/data-probability-analyzer-main.git
cd data-probability-analyzer


2) Install dependencies

pip install -r requirements.txt

3) Run the app

streamlit run app.py


 Use Cases

* Data analysis for beginners
* Understanding probability concepts
* Quick dataset exploration
* Educational demonstrations
* Mini data science projects


 Future Improvements

* Correlation heatmap
* Pairplot visualization
* Bayes theorem implementation
* UI enhancements (themes & animations)
* Deployment to cloud platforms


Author

Adithya Jeevakumar


