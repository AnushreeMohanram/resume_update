# AI Resume Updater

A modern web application that automatically updates your resume based on job descriptions using AI. Built with Python Flask backend and a beautiful, responsive frontend.

## Features

- 📄 **PDF Resume Upload**: Drag & drop or click to upload your PDF resume
- 🤖 **AI-Powered Updates**: Uses OpenAI GPT-4 to tailor your resume to specific job descriptions
- 🎯 **Smart Tailoring**: Automatically adjusts content, keywords, and formatting to match job requirements
- 📱 **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- ⚡ **Real-time Processing**: Instant feedback and progress tracking
- 📥 **PDF Download**: Download your updated resume as a professional PDF

## Prerequisites

- Python 3.8 or higher
- OpenAI API key

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**:
   Create a `.env` file in the project root and add:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```
   
   You can get an API key from [OpenAI's website](https://platform.openai.com/api-keys)

## Usage

1. **Start the application**:
   ```bash
   python app.py
   ```

2. **Open your browser** and go to `http://localhost:5000`

3. **Follow the 3-step process**:
   - **Step 1**: Upload your PDF resume
   - **Step 2**: Paste the job description
   - **Step 3**: Download your updated resume

## How It Works

1. **Resume Analysis**: The system extracts text content from your uploaded PDF resume
2. **Job Description Analysis**: AI analyzes the job description to identify key requirements, skills, and keywords
3. **Smart Tailoring**: The AI updates your resume by:
   - Tailoring the professional summary to match job requirements
   - Reordering and emphasizing relevant skills and experiences
   - Rewriting bullet points with action verbs and quantifiable achievements
   - Adding relevant keywords naturally
   - Maintaining professional tone and structure
4. **PDF Generation**: Creates a professional PDF version of your updated resume

## File Structure

```
resume/
├── app.py                 # Main Flask application
├── resume_processor.py    # Core resume processing logic
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .env                  # Environment variables (create this)
├── templates/
│   └── index.html        # Main web interface
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── script.js     # Frontend JavaScript
├── uploads/              # Temporary file uploads
└── generated_resumes/    # Generated PDF files
```

## API Endpoints

- `GET /` - Main application page
- `POST /upload` - Upload and process PDF resume
- `POST /update-resume` - Update resume based on job description
- `GET /download/<filename>` - Download generated PDF

## Configuration

### Environment Variables

Create a `.env` file with:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### Customization

You can customize the application by modifying:

- **AI Model**: Change the model in `resume_processor.py` (default: gpt-4)
- **Styling**: Modify `static/css/style.css` for custom appearance
- **Processing Logic**: Adjust prompts and logic in `resume_processor.py`

## Security Features

- File type validation (PDF only)
- File size limits (16MB max)
- Secure filename handling
- Temporary file cleanup
- Input sanitization

## Troubleshooting

### Common Issues

1. **"OpenAI API key not found"**
   - Make sure you have a `.env` file with your API key
   - Verify the API key is valid and has sufficient credits

2. **"File upload failed"**
   - Ensure the file is a valid PDF
   - Check file size (must be under 16MB)
   - Verify upload directory permissions

3. **"Resume update failed"**
   - Check your internet connection
   - Verify OpenAI API is accessible
   - Ensure job description is not empty

### Performance Tips

- Use clear, well-formatted PDF resumes for best results
- Provide detailed job descriptions for more accurate tailoring
- Ensure stable internet connection for AI processing

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions, please check the troubleshooting section above or create an issue in the project repository.
