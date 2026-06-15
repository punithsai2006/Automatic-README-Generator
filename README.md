Description
The AI README Generator is a Streamlit-based web application designed to automate the creation of comprehensive and professional README.md files for your projects. By simply providing the path to your project folder, the application intelligently scans your codebase, analyzes its content, and leverages the power of Google's Gemini AI model to generate a well-structured and relevant README.md. This generated file can then be instantly previewed within the application and downloaded for immediate use.

This tool aims to streamline the documentation process, allowing developers to focus more on coding while ensuring their projects are well-documented and easily understandable.

Features
Intuitive User Interface: Built with Streamlit, offering a simple and engaging web interface.
Automated File Reading: Scans a specified project directory, intelligently filtering out common development and version control folders like venv, __pycache__, and .git.
Multi-Language Support: Capable of reading and processing content from various common file types, including Python (.py), HTML (.html), CSS (.css), JavaScript (.js), Java (.java), plain text (.txt), and existing Markdown files (.md).
AI-Powered README Generation: Utilizes the Google Gemini API (specifically the gemini-2.5-flash model, as per common practice with the SDK) to analyze project content and generate a descriptive, professional README.
Instant Preview: Displays the generated Markdown directly within the application for immediate review.
Download Option: Provides a convenient button to download the generated README as a README.md file.
Technologies Used
Python: The core programming language for the entire application.
Streamlit: For building the interactive and user-friendly web interface.
Google Generative AI (Gemini API): The artificial intelligence engine responsible for analyzing project content and generating the README.
python-dotenv: Used for securely loading environment variables, such as the API key, from a .env file.
os: Python's built-in module for interacting with the operating system, primarily used for file system operations like walking directories and joining paths.
Installation
To set up and run the AI README Generator locally, follow these steps:

Clone the Repository (or acquire the project files):

git clone https://github.com/your-username/ai-readme-generator.git
cd ai-readme-generator
(If you don't have a repository, navigate to the directory where you've saved the project files.)

Create a Virtual Environment (Recommended): This isolates project dependencies from your system's Python packages.

python -m venv venv
Activate the Virtual Environment:

On Windows:
.\venv\Scripts\activate
On macOS/Linux:
source venv/bin/activate
Install Dependencies: Install all required Python packages using the requirements.txt file:

pip install -r requirements.txt
Set Up Google Gemini API Key:

Obtain an API key from Google AI Studio.
Create a new file named .env in the root directory of your project (the same directory as app.py). You might want to create a .env.example file for template.
Add your API key to this file in the following format:
GEMINI_API_KEY="YOUR_GEMINI_API_KEY_HERE"
Important: Never commit your .env file to version control. If you create a .env.example, ensure sensitive information like API keys are not present in it.
Usage
Run the Streamlit Application: Ensure your virtual environment is active, then execute the following command in your terminal:

streamlit run app.py
Access the Application: Your default web browser should automatically open to the Streamlit application (typically at http://localhost:8501). If it doesn't, navigate there manually.

Generate README:

In the application's text input field, enter the absolute or relative path to the project folder for which you want to generate a README. For example, to generate a README for the current project, you can enter . (dot) or the full path.
Click the "Generate README" button.
The application will display "Reading files..." and "Generating README using AI..." messages.
Once completed, the generated README will be displayed on the page, and a "Download README" button will appear, allowing you to save the README.md file.
Folder Structure
.
├── app.py                  # The main Streamlit application script.
├── file_reader.py          # Contains the logic for recursively reading project files and filtering.
├── readme_generator.py     # Handles interaction with the Google Gemini API for README generation.
├── requirements.txt        # Lists all Python dependencies required for the project.
└── .env                    # (Optional) Environment file to store the GEMINI_API_KEY (create this manually).
Future Enhancements
Improved UI/UX:
Add a file picker dialog for folder selection instead of manual path input.
Allow users to specify files or directories to explicitly include or exclude from the analysis.
Provide a default folder path (e.g., the current working directory) on load.
Customization Options:
Enable users to select which sections (e.g., Features, Installation) should be included in the generated README.
Offer options to adjust AI model parameters (e.g., creativity, verbosity, output language).
Implement templates for different project types (e.g., web app, data science project, Python library) to guide AI generation.
Broader File Support:
Extend allowed_extensions to include more programming languages (e.g., Ruby, Go, C++, Rust) and configuration files (e.g., YAML, JSON, XML).
Intelligent handling of binary files or very large files to prevent performance issues.
Advanced AI Features:
Integrate contextual questions to better understand the project's purpose and scope from user input.
Ability to generate other project documentation files like CONTRIBUTING.md, LICENSE, or CODE_OF_CONDUCT.md.
GitHub/GitLab API integration to automatically fetch repository metadata (description, topics, license info) for better context.
Dockerization: Provide a Dockerfile for easy deployment and containerization.
Contributing
Contributions are highly welcome! If you have ideas for improvements, new features, or bug fixes, please consider contributing to this project.

Fork the repository.
Create a new branch for your feature or bug fix (git checkout -b feature/your-feature-name or bugfix/issue-description).
Make your changes.
Commit your changes with a clear and descriptive message (git commit -m 'feat: Add new feature for X' or fix: Resolve Y bug).
Push to your branch (git push origin feature/your-feature-name).
Open a Pull Request against the main branch, detailing your changes and their benefits.
Please ensure your code adheres to good coding practices, includes appropriate comments, and passes any relevant tests (if testing is implemented).

License
This project is licensed under the MIT License. You are free to use, modify, and distribute this software, provided the original copyright and license notice are included.

MIT License

Copyright (c) 2026 Punith Sai

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
