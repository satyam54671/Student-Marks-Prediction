# Student Marks Prediction - Machine Learning Web Application

A professional web application that predicts student marks based on study hours using Linear Regression. Built with Flask, Python, and modern web technologies.

## 🚀 Features

- **Machine Learning Model**: Linear Regression trained on real student data
- **Interactive Web Interface**: Beautiful, responsive design with modern UI/UX
- **Real-time Predictions**: Instant predictions with motivational feedback
- **Data Statistics**: Comprehensive dataset analysis and insights
- **Mobile Responsive**: Works perfectly on all devices
- **Professional Design**: Perfect for showcasing on LinkedIn and portfolios

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Machine Learning**: Scikit-learn, Pandas, NumPy
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with gradients and animations
- **Icons**: Font Awesome
- **Fonts**: Google Fonts (Poppins)

## 📊 Dataset

The model is trained on a dataset containing:
- **200 students** with study hours and corresponding marks
- **Study hours**: Range from ~5 to ~9 hours per day
- **Student marks**: Range from ~68% to ~87%
- **Correlation**: Strong positive correlation between study hours and marks

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project files**
   ```bash
   # Make sure you have these files in your directory:
   # - app.py
   # - student_info.csv
   # - templates/index.html
   # - requirements.txt
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   - Navigate to `http://localhost:5000`
   - The application will automatically load and display

## 📱 How to Use

1. **Enter Study Hours**: Input the number of hours you study per day (0-24)
2. **Get Prediction**: Click "Predict Marks" to see your predicted performance
3. **View Statistics**: Check the dataset statistics on the right panel
4. **Explore Features**: Learn about the project capabilities

## 🎯 Model Details

- **Algorithm**: Linear Regression (y = mx + c)
- **Training Data**: 160 samples (80% of dataset)
- **Test Data**: 40 samples (20% of dataset)
- **Accuracy**: High correlation coefficient
- **Formula**: Marks = 3.94 × Study_Hours + 50.45

## 📈 Project Structure

```
Student Marks Prediction/
├── app.py                 # Flask application
├── student_info.csv       # Dataset
├── templates/
│   └── index.html        # Main web interface
├── requirements.txt      # Python dependencies
├── Student_marks_prediction.ipynb  # Original Jupyter notebook
└── README.md            # This file
```

## 🌟 Key Features for LinkedIn Showcase

### Technical Excellence
- **Machine Learning Implementation**: Real ML model with scikit-learn
- **Web Development**: Full-stack application with Flask
- **Data Analysis**: Comprehensive data preprocessing and visualization
- **API Design**: RESTful API endpoints for predictions and statistics

### User Experience
- **Modern UI/UX**: Professional gradient design with animations
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Interactive Elements**: Real-time predictions with loading states
- **Error Handling**: Robust input validation and error messages

### Professional Presentation
- **Clean Code**: Well-structured, commented code
- **Documentation**: Comprehensive README and inline comments
- **Deployment Ready**: Easy to deploy on platforms like Heroku, Vercel, or AWS

## 🚀 Deployment Options

### Local Development
```bash
python app.py
```

### Production Deployment
1. **Heroku**: Add `Procfile` and deploy via Git
2. **Vercel**: Deploy with Vercel CLI
3. **AWS**: Deploy on EC2 or Elastic Beanstalk
4. **Docker**: Containerize with Dockerfile

## 📊 Model Performance

- **Training Accuracy**: High correlation between study hours and marks
- **Prediction Range**: 0-100% marks based on study hours
- **Validation**: Input validation for realistic study hours (0-24)
- **Motivational Feedback**: Personalized messages based on predicted performance

## 🎨 Customization

### Styling
- Modify colors in `templates/index.html` CSS section
- Change gradients, fonts, or layout as needed
- Add your own branding and colors

### Functionality
- Add more features like study tips
- Include additional student data fields
- Implement user accounts and prediction history

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📞 Contact

For questions or collaboration opportunities, connect with me on LinkedIn!

---

**Built with ❤️ for showcasing Machine Learning and Web Development skills**
