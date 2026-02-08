# 📄 ATS Resume Expert - NLP Based Resume Analysis

An intelligent ATS (Applicant Tracking System) resume analysis tool powered by Google's Generative AI (Gemini) that evaluates resumes against job descriptions to provide detailed feedback and match percentage.

## 🚀 Features

- **📊 ATS Match Score**: Get an instant percentage match between your resume and the job description
- **🔍 Missing Keywords**: Identify keywords from the job description that are missing from your resume
- **💡 Expert Feedback**: Receive professional feedback from an AI "Technical HR Manager"
- **📄 PDF Support**: Upload resumes in PDF format for analysis
- **🎨 Modern UI**: Clean and intuitive Streamlit interface
- **🤖 AI-Powered**: Leverages Google's state-of-the-art Gemini 2.5 Flash model

## 📋 Prerequisites

- Python 3.8 or higher
- Google API Key for accessing the Gemini API
- pip package manager

## 🛠️ Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the project root directory and add your Google API key:
   ```
   GOOGLE_API_KEY="your_api_key_here"
   ```

## 🚦 Usage

1. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```

2. The application will open in your default web browser

3. **Enter Job Description**: Paste the complete job description in the text area

4. **Upload Resume**: Click on "Browse files" and select your resume in PDF format

5. **Get Analysis**:
   - Click "Tell Me About My Resume" for detailed feedback from a Technical HR perspective
   - Click "Percentage Match" to get the ATS match score and missing keywords

## 📁 Project Structure

```
NLP_Resume_ATS_Score/
├── app.py                # Main Streamlit application
├── requirements.txt      # Project dependencies
├── check_models.py       # Utility to check available Gemini models
├── .env                 # Environment variables (contains API key)
└── README.md            # Project documentation
```

## 🧠 Key Components

### Main Application [app.py](app.py)
- **PDF Text Extraction**: Extracts text from uploaded PDF resumes
- **Gemini API Integration**: Sends resume text and job description to Google's AI
- **Streamlit UI**: Provides the user interface for interaction
- **Prompt Engineering**: Crafted prompts for different analysis perspectives

### Dependencies [requirements.txt](requirements.txt)
- `streamlit`: Web application framework
- `google-generativeai`: Google's generative AI library
- `python-dotenv`: Environment variable management
- `pypdf` and `PyPDF2`: PDF text extraction libraries (fallback support)

### Model Checker [check_models.py](check_models.py)
- Utility script to list available Gemini AI models
- Verifies API connectivity
- Provides model information and supported capabilities

## 🔧 Configuration

### Environment Variables
The `.env` file contains sensitive configuration:
```
GOOGLE_API_KEY="your_api_key_here"
```

You can obtain a Google API key from the [Google AI Studio](https://makersuite.google.com/).

### Model Selection
The application uses `gemini-2.5-flash` by default, which offers excellent performance and cost efficiency. You can change this in [app.py:22](app.py:22) if other models are available.

## 📊 How It Works

1. **Text Extraction**: When you upload a resume, the application extracts all text from the PDF file
2. **AI Analysis**: The resume text and job description are sent to Google's Gemini model
3. **Analysis Generation**:
   - **Resume Review**: AI acts as a Technical HR Manager, highlighting strengths and areas for improvement
   - **ATS Match Score**: AI evaluates how well the resume matches the job description requirements
4. **Result Display**: Results are presented in a clear, easy-to-read format

## 🎯 Use Cases

- **Job Seekers**: Improve their resumes by identifying missing keywords
- **Recruiters**: Quickly evaluate candidate matches
- **Career Coaches**: Help clients optimize their resumes for specific roles
- **Students**: Prepare their resumes for internships or entry-level positions

## 🔮 Future Enhancements

- Support for additional document formats (DOCX, TXT)
- More detailed analysis reports
- Resume optimization suggestions
- Batch resume processing
- Historical analysis tracking
- Industry-specific analysis templates

## 📝 License

This project is for educational and personal use. Please respect the terms of service of all third-party APIs used.

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit pull requests.

## 📞 Support

If you encounter any issues or have questions:
1. Check that your API key is correctly configured
2. Verify you have all dependencies installed
3. Ensure you're using Python 3.8 or higher
4. Check the [Google AI Studio documentation](https://ai.google.dev/docs) for API-related issues

---

**Built with ❤️ using Streamlit and Google Generative AI**